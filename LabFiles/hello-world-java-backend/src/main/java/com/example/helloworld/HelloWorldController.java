package com.example.helloworld;

import java.util.Map;

import org.springframework.web.bind.annotation.GetMapping;
import org.springframework.web.bind.annotation.RestController;

@RestController
public class HelloWorldController {

    @GetMapping("/")
    public Map<String, String> helloWorld() {
        return Map.of("message", "Hello, World!");
    }
}