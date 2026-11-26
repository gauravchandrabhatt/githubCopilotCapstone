# Library App

## Description

Library App is a modular application designed to manage library operations such as book loans, patron management, and inventory tracking. It is built using .NET and follows a clean architecture approach to ensure scalability and maintainability.

## Project metadata

- Upstream Dependencies: .NET 9 SDK, Microsoft.Extensions.Configuration 8.0.0, Microsoft.Extensions.DependencyInjection 8.0.0, xUnit 2.5.3, coverlet.collector 6.0.0, and the project references for the application core and infrastructure layers.
- Downstream Consumers: This library sample is consumed by the console application and the xUnit test suite in this repo.
- External APIs: None configured. The application reads local JSON files from the `src/Library.Console/Json` folder.
- Main Branch: main
- Build Tool: .NET SDK / MSBuild via `dotnet build`
- Critical Env Variables: `JsonPaths` entries in `src/Library.Console/appSettings.json` for authors, books, book items, patrons, and loans.
- Deployment Pipeline: Azure DevOps build and release configuration is targeted for delivery, but this sample project does not include a live release pipeline.
- Test Framework: xUnit with the Microsoft .NET test SDK and Coverlet.
- Code Coverage Goal: 80% for the application core and service logic.
- Security Scanning: GitHub Dependabot and secret scanning are recommended; no production security workflow is defined in this sample.
- Observation/Logging: Console execution output and simple app-level logging; no centralized observability platform is configured.
- GitHub Repository: https://github.com/gauravchandrabhatt/EliteaCapsGitRepo
- API Documentation: Not applicable to this console-based library sample.
- JIRA Board: Not configured.
- On-Call Rotation: Not configured.
- Current Version: 1.0.0
- Last Updated: 2026-09-21

## Project Structure

- `AccelerateDevGHCopilot.sln` - Solution file for the project.
- `src/`
  - `Library.ApplicationCore/`
    - `Entities/` - Contains core domain entities.
    - `Enums/` - Defines enumerations used across the application.
    - `Interfaces/` - Declares interfaces for core abstractions.
    - `Services/` - Implements business logic and domain services.
    - `Library.ApplicationCore.csproj` - Project file for the Application Core.
  - `Library.Console/`
    - `appSettings.json` - Configuration file for the console application.
    - `CommonActions.cs` - Contains reusable actions for the console app.
    - `ConsoleApp.cs` - Main application logic for the console interface.
    - `ConsoleState.cs` - Manages the state of the console application.
    - `Program.cs` - Entry point for the console application.
    - `Json/` - Contains JSON-related utilities or data.
    - `Library.Console.csproj` - Project file for the Console application.
  - `Library.Infrastructure/`
    - `Data/` - Contains data access implementations.
    - `Library.Infrastructure.csproj` - Project file for the Infrastructure layer.
- `tests/`
  - `UnitTests/`
    - `LoanFactory.cs` - Factory for creating test data related to loans.
    - `PatronFactory.cs` - Factory for creating test data related to patrons.
    - `ApplicationCore/` - Contains unit tests for the Application Core.
    - `UnitTests.csproj` - Project file for unit tests.

## Key Classes and Interfaces

- **Entities**
  - `Book` - Represents a book in the library.
  - `Patron` - Represents a library patron.
  - `Loan` - Represents a loan transaction.
- **Interfaces**
  - `IBookRepository` - Interface for book-related data operations.
  - `IPatronRepository` - Interface for patron-related data operations.
  - `ILoanService` - Interface for managing loan operations.
- **Services**
  - `LoanService` - Implements loan-related business logic.
  - `NotificationService` - Handles notifications for overdue loans.

## Usage

1. Clone the repository:

   ```bash
   git clone <repository-url>
   ```

2. Open the solution file `AccelerateDevGHCopilot.sln` in Visual Studio.

3. Build the solution to restore dependencies and compile the code.

4. Run the console application:

   ```bash
   dotnet run --project src/Library.Console/Library.Console.csproj
   ```

5. Execute unit tests:

   ```bash
   dotnet test tests/UnitTests/UnitTests.csproj
   ```

## License

This project is licensed under the MIT License. See the `LICENSE` file for details.

