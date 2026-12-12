# WeightTracker Android Application

Developer: Justin Carlo Florida

Course: CS-499 Computer Science Capstone

Enhancement One: Software Design and Engineering

Final Project: Module Seven

## Project Overview

This application was originally developed for CS-360 using Java,
Android Studio, and SQLite. It allows users to create accounts,
record daily weights, manage weight goals, view weight history,
and configure SMS notifications.

For my CS-499 enhancement, I improved the application's code
organization, input validation, progress visualization, account
security, and database migration process.

## Enhancements

- Reusable weight and date validation
- Improved weight goal validation
- Signed weight-change calculations
- Custom weight-progress chart
- Salted PBKDF2-HMAC-SHA256 password hashing
- Improved account registration and login validation
- Non-destructive SQLite database migration
- Expanded unit testing

## Software Design

WeightEntryValidator.java provides shared validation rules for
weight entries and goals.

WeightProgressChart.java displays weight trends without requiring
an external chart library.

PasswordSecurity.java separates password hashing and verification
from the application's activities and database operations.

DatabaseWT.java manages SQLite operations and upgrades existing
version-one account credentials without dropping database tables.

## Testing

The enhanced application includes unit tests for weight validation,
date validation, weight-change calculations, password hashing,
and password verification.

For Module Seven, I reviewed the existing enhancements and expanded
the unit tests to cover additional boundary values and authentication
edge cases.

During Module Seven, I expanded the enhancement-specific unit tests 
from eight to fifteen to address instructor feedback and improve 
testing coverage. All sixteen local unit tests, including the original 
example test, passed successfully with zero failures, errors, or skipped 
tests. I also successfully built and installed both the original and 
enhanced applications using Android Studio and Gradle. Additional emulator 
testing verified account authentication, password validation, weight history, 
weight-change calculations, progress visualization, and weight entry editing. 
Using Android Studio's Database Inspector, I confirmed that the SQLite database 
was using version two and that all eight user accounts had credentials matching 
the expected PBKDF2 hash format.

## How to Run

1. Open the enhanced project in Android Studio.
2. Allow Gradle to synchronize the project.
3. Use an Android emulator or compatible Android device.
4. Build and run the application.
5. Create an account or log in to an existing account.

## Course Outcomes

- CO3: Computing solutions and problem-solving
- CO4: Software design, reusable components, and testing
- CO5: Secure password handling and data protection

## Limitations

This is a student application. Password storage has been improved,
but the entire SQLite database is not encrypted. Additional security
review and testing would be required before production use.