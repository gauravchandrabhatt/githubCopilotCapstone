# Hello World Java Backend

This is a minimal Java backend project for GitHub Copilot practice tasks. It uses Spring Boot and exposes one endpoint:

```text
GET http://localhost:8080/
```

Response:

```json
{"message":"Hello, World!"}
```

## Requirements

- Java 17 or newer
- Maven 3.9 or newer

## Run the tests

From this directory, run:

```powershell
mvn test
```

## Run the application

```powershell
mvn spring-boot:run
```

Then open `http://localhost:8080/` in a browser or call it with an HTTP client.