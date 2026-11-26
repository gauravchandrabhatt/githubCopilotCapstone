# Microsoft Lab Exercises
<!-- Change the title above as appropriate -->

This repo contains exercises and supporting files for Microsoft skilling content.

The exercises may be used in both self-paced skilling experiences on [Microsoft Learn](https://learn.microsoft.com) and in Microsoft authorized instructor-led training.
<!-- Update thr paragraph above with a link to a specific Learning Path or course as appropriate -->

## Project metadata

- Upstream Dependencies: .NET 9 SDK, xUnit, coverlet, and Microsoft.Extensions.* packages used by the sample library application.
- Downstream Consumers: GitHub Copilot lab participants and the sample library console app and unit test projects in this repo.
- External APIs: None configured in the current repository; data is read from local JSON files within the sample app.
- Main Branch: main
- Build Tool: .NET SDK / MSBuild via `dotnet build`
- Critical Env Variables: `JsonPaths` values defined in `src/Library.Console/appSettings.json` for the data files used by the console app.
- Deployment Pipeline: Azure DevOps build and release configuration is intended for production delivery, but is not yet automated in this repo.
- Test Framework: xUnit with coverlet for coverage collection.
- Code Coverage Goal: 80% for the application core logic and test suite.
- Security Scanning: GitHub Dependabot and secret scanning are recommended; no custom workflow is currently configured in this repo.
- Observation/Logging: Console output is used for execution feedback; centralized telemetry is not configured.
- GitHub Repository: https://github.com/gauravchandrabhatt/EliteaCapsGitRepo
- API Documentation: Not applicable to this learning repo; the sample app exposes no public HTTP API.
- JIRA Board: Not configured.
- On-Call Rotation: Not configured.
- Current Version: 1.0.0
- Last Updated: 2026-09-21

## Information for MCTs
<!-- You can remove this section if the exercises will not be used to support Microsoft Official Curriculum ILT -->

**Are you an MCT?** - Have a look at our [GitHub User Guide for MCTs](https://microsoftlearning.github.io/MCT-User-Guide/)

Any MCT (Microsoft Certified Trainer) can submit a pull request to the code or content in the GitHub repro. Microsoft and the course author will then triage and include content and lab code changes as needed. You can submit bugs, changes, improvement, and ideas. Find a new Azure or Microsoft 365 feature before we have? Submit a new demo!
