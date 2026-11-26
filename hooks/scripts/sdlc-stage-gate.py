#!/usr/bin/env python3
"""Deterministic filesystem and pipeline-state checks for SDLC stage gates."""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path
from typing import Any


ROOT = Path(__file__).resolve().parents[2]
STATE_FILE = "docs/pipeline-state.json"
PASSED_PREVIOUS_GATES = {"auto-advanced", "completed"}
APPROVALS_ALLOWING_ADVANCE = {"approved", "not-required"}


class GateError(Exception):
    pass


def repo_path(value: str) -> tuple[str, Path]:
    relative = value.replace("\\", "/")
    candidate = (ROOT / relative).resolve()
    try:
        candidate.relative_to(ROOT)
    except ValueError as exc:
        raise GateError(f"Path must stay inside the repository: {value}") from exc
    return relative, candidate


def load_state(state_path: str, story_id: str) -> dict[str, Any]:
    relative, path = repo_path(state_path)
    if path != (ROOT / STATE_FILE).resolve():
        raise GateError(f"Pipeline state must be {STATE_FILE}")
    if not path.is_file():
        raise GateError(f"Pipeline state file does not exist: {relative}")
    try:
        state = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, UnicodeError, json.JSONDecodeError) as exc:
        raise GateError(f"Cannot read valid JSON from {relative}: {exc}") from exc
    if not isinstance(state, dict) or state.get("storyId") != story_id:
        raise GateError(f"{relative} does not identify the active story {story_id!r}")
    if not isinstance(state.get("stages"), list):
        raise GateError(f"{relative} must contain a stages array")
    return state


def stage_index(state: dict[str, Any], artifact: str) -> int:
    target = artifact.replace("\\", "/")
    matches = [
        index
        for index, stage in enumerate(state["stages"])
        if isinstance(stage, dict)
        and str(stage.get("artifact", "")).replace("\\", "/") == target
    ]
    if len(matches) != 1:
        raise GateError(
            f"Expected exactly one pipeline stage for {target!r}; found {len(matches)}"
        )
    return matches[0]


def check_stage_gate(stage: dict[str, Any], label: str) -> None:
    gate = stage.get("gate")
    if not isinstance(gate, dict):
        raise GateError(f"{label} has no gate record")
    gate_status = gate.get("status")
    if gate_status in {"blocked", "awaiting-approval", "approval-denied"}:
        raise GateError(f"{label} gate is {gate_status!r}")
    blockers = gate.get("blockers", [])
    if not isinstance(blockers, list) or blockers:
        raise GateError(f"{label} has unresolved blockers: {blockers}")
    approval = gate.get("approval", {})
    if isinstance(approval, dict):
        approval_status = approval.get("status", "not-required")
        if approval_status not in APPROVALS_ALLOWING_ADVANCE:
            raise GateError(f"{label} approval is {approval_status!r}")


def check_pre(state: dict[str, Any], artifact: str, inputs: list[str]) -> list[str]:
    index = stage_index(state, artifact)
    evidence: list[str] = []
    for previous in state["stages"][:index]:
        if not isinstance(previous, dict):
            raise GateError("Pipeline stages must be JSON objects")
        artifact_name = str(previous.get("artifact", "<unknown>"))
        if previous.get("status") != "completed":
            raise GateError(f"Preceding stage is not completed: {artifact_name}")
        validation = previous.get("validation")
        if not isinstance(validation, dict) or validation.get("status") != "passed":
            raise GateError(f"Preceding stage validation did not pass: {artifact_name}")
        check_stage_gate(previous, artifact_name)
        if previous["gate"].get("status") not in PASSED_PREVIOUS_GATES:
            raise GateError(f"Preceding stage did not advance: {artifact_name}")
        evidence.append(f"preceding stage passed: {artifact_name}")

    current_stage = state["stages"][index]
    check_stage_gate(current_stage, artifact)
    validation = current_stage.get("validation", {})
    gate = current_stage.get("gate", {})
    if (
        current_stage.get("status") != "not-started"
        or not isinstance(validation, dict)
        or validation.get("status") != "not-run"
        or not isinstance(gate, dict)
        or gate.get("status") != "not-evaluated"
    ):
        raise GateError(
            f"Stage is not in a ready-to-start state: {artifact}; reset or resolve "
            "pipeline-state.json before retrying"
        )
    _, output_path = repo_path(artifact)
    resolved_output = output_path.relative_to(ROOT).as_posix()
    if not resolved_output.startswith("docs/"):
        raise GateError("Stage artifact must be inside docs/")
    for input_path in inputs:
        relative, path = repo_path(input_path)
        if not path.is_file() or path.stat().st_size == 0:
            raise GateError(f"Required input is missing or empty: {relative}")
        if path == output_path:
            raise GateError("Stage output path must not also be a required input")
        evidence.append(f"input exists and is non-empty: {relative}")
    return evidence


def check_post(story_id: str, artifact: str, markers: list[str]) -> list[str]:
    relative, path = repo_path(artifact)
    if not path.is_file() or path.stat().st_size == 0:
        raise GateError(f"Expected output is missing or empty: {relative}")
    try:
        content = path.read_text(encoding="utf-8")
    except (OSError, UnicodeError) as exc:
        raise GateError(f"Cannot read output as UTF-8 text: {relative}: {exc}") from exc
    if story_id not in content:
        raise GateError(f"Output does not identify the active story {story_id!r}")
    evidence = [f"output exists and is non-empty: {relative}", "story identity found"]
    for marker in markers:
        if not marker:
            raise GateError("Required markers must not be empty")
        if marker not in content:
            raise GateError(f"Required output marker is missing: {marker!r}")
        evidence.append(f"required marker found: {marker}")
    return evidence


def record_validation(
    state_path: str,
    story_id: str,
    artifact: str,
    evidence: list[str],
    error: str | None,
    semantic_status: str,
) -> None:
    state_relative, path = repo_path(state_path)
    state = load_state(state_relative, story_id)
    index = stage_index(state, artifact)
    stage = state["stages"][index]
    if not isinstance(stage, dict):
        raise GateError(f"Stage record for {artifact!r} must be a JSON object")
    validation_status = (
        "failed" if error else semantic_status if semantic_status != "not-run" else "not-run"
    )
    stage["validation"] = {
        "status": validation_status,
        "reason": error
        or (
            "Deterministic checks passed; semantic validation was not supplied."
            if semantic_status == "not-run"
            else "Deterministic and semantic stage-gate checks passed."
        ),
        "evidence": evidence,
    }
    if error or semantic_status == "failed":
        failure_reason = error or "Semantic artifact validation failed."
        gate = stage.setdefault("gate", {})
        if not isinstance(gate, dict):
            raise GateError(f"Gate record for {artifact!r} must be a JSON object")
        gate["status"] = "blocked"
        gate["reason"] = failure_reason
        gate.setdefault("blockers", [])
        if isinstance(gate["blockers"], list) and failure_reason not in gate["blockers"]:
            gate["blockers"].append(failure_reason)
    elif semantic_status == "passed":
        gate = stage.get("gate")
        if (
            isinstance(gate, dict)
            and not gate.get("blockers")
            and gate.get("status")
            not in {"blocked", "awaiting-approval", "approval-denied"}
        ):
            approval = gate.get("approval", {})
            approval_status = (
                approval.get("status", "not-required")
                if isinstance(approval, dict)
                else "not-required"
            )
            gate["status"] = {
                "pending": "awaiting-approval",
                "denied": "approval-denied",
            }.get(
                approval_status,
                "eligible"
                if approval_status in APPROVALS_ALLOWING_ADVANCE
                else "blocked",
            )
            gate["reason"] = (
                "Deterministic and semantic checks passed; advancement is ready."
                if gate["status"] == "eligible"
                else f"Required approval is {approval_status}."
            )
    else:
        gate = stage.get("gate")
        if isinstance(gate, dict) and gate.get("status") == "not-evaluated":
            gate["reason"] = (
                "Deterministic checks passed; semantic validation remains pending."
            )
    path.write_text(json.dumps(state, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")


def emit(ok: bool, phase: str, artifact: str, evidence: list[str], error: str | None) -> None:
    print(
        json.dumps(
            {
                "ok": ok,
                "phase": phase,
                "artifact": artifact,
                "evidence": evidence,
                "error": error,
            },
            ensure_ascii=False,
        )
    )


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("phase", choices=("pre", "post"))
    parser.add_argument("--story-id", required=True)
    parser.add_argument("--artifact", required=True)
    parser.add_argument("--state", default=STATE_FILE)
    parser.add_argument("--input", action="append", default=[])
    parser.add_argument("--require-marker", action="append", default=[])
    parser.add_argument(
        "--semantic-validation",
        choices=("not-run", "passed", "failed"),
        default="not-run",
    )
    parser.add_argument("--semantic-reason")
    parser.add_argument(
        "--record",
        action="store_true",
        help="Write the deterministic validation result and gate to the state file.",
    )
    args = parser.parse_args()

    evidence: list[str] = []
    error: str | None = None
    try:
        if not args.story_id.strip():
            raise GateError("Story ID must not be empty")
        if args.record and args.phase != "post":
            raise GateError("--record is valid only for the post phase")
        if args.phase != "post" and args.semantic_validation != "not-run":
            raise GateError("--semantic-validation is valid only for the post phase")
        if args.semantic_validation == "failed" and not args.semantic_reason:
            raise GateError("--semantic-reason is required when semantic validation failed")
        state = load_state(args.state, args.story_id)
        if args.phase == "pre":
            evidence = check_pre(state, args.artifact, args.input)
        else:
            evidence = check_post(args.story_id, args.artifact, args.require_marker)
            stage_index(state, args.artifact)
            if args.semantic_validation == "failed":
                error = args.semantic_reason
            elif args.semantic_validation == "passed":
                evidence.append("semantic artifact validation passed")
        if args.record:
            record_validation(
                args.state,
                args.story_id,
                args.artifact,
                evidence,
                error,
                args.semantic_validation,
            )
            if error is None:
                updated_state = load_state(args.state, args.story_id)
                updated_stage = updated_state["stages"][stage_index(updated_state, args.artifact)]
                updated_gate = updated_stage.get("gate", {})
                if not isinstance(updated_gate, dict) or updated_gate.get("status") != "eligible":
                    error = (
                        updated_gate.get("reason", "Stage gate is not eligible.")
                        if isinstance(updated_gate, dict)
                        else "Stage gate record is invalid."
                    )
    except (GateError, OSError) as exc:
        error = str(exc)
        if args.record and args.phase == "post":
            try:
                record_validation(
                    args.state,
                    args.story_id,
                    args.artifact,
                    evidence,
                    error,
                    args.semantic_validation,
                )
            except (GateError, OSError) as record_error:
                error = f"{error}; state update failed: {record_error}"

    emit(
        error is None,
        args.phase,
        args.artifact,
        evidence,
        error,
    )
    return 0 if error is None else 2


if __name__ == "__main__":
    sys.exit(main())
