
# Software Design and Engineering

## CS-360: WeightTracker Android Application

**Justin Carlo Florida**

CS-499 Computer Science Capstone  
Southern New Hampshire University  
December 2026

[Return to My ePortfolio](https://jcfloridadev.github.io/)

---

## 1. Artifact Description

For my Software Design and Engineering enhancement, I selected my WeightTracker Android application, which I originally developed in August 2026 for CS-360: Mobile Architecture and Programming at Southern New Hampshire University. The application was created using Java, Android Studio, and SQLite. I enhanced the application in November 2026 and completed my final review and additional testing in December 2026 for my ePortfolio and final project submission. It allows users to create an account, log in, record their weight, set goals, review previous entries, and manage SMS notifications. I selected this project because it demonstrates my experience with Android development and provides an opportunity to improve an application I had already built.

## 2. Justification for Inclusion and Enhancements

I chose WeightTracker for my ePortfolio because I wanted to show how I could improve an application I had already developed. Although the original application worked, I identified areas where I could make it more useful, reliable, and secure. One improvement involved creating a reusable `WeightEntryValidator.java` class to check weight values and dates before saving them to the database. I also improved the dashboard by adding weight-change calculations and a line chart that allows users to see their progress over time. Previously, the application displayed weight history without showing the actual differences between entries. These changes made the information easier to understand.

Another important improvement involved account security. The original application stored passwords in plaintext within the SQLite database, which created a potential security risk if someone gained unauthorized access to the database. To address this issue, I added a `PasswordSecurity.java` class that uses salted PBKDF2-HMAC-SHA256 password hashing with 210,000 iterations and updated the login and registration process. This separates password hashing and verification from the application's activities and database operations while improving the protection of stored credentials. I also improved the database upgrade process to preserve existing records instead of deleting the tables. During testing, I was able to log in using my existing account without registering again, and my previous weight entries were still available. In addition, I organized the new functionality into separate Java classes and added comments identifying the CS-499 modifications. These changes helped make the application easier to maintain and demonstrate my skills in software development, database management, and secure coding.

I also considered the design and maintenance of the application when implementing these enhancements. Instead of repeating validation rules across different activities, I created a reusable class to provide consistent validation throughout the application. I developed a custom `WeightProgressChart.java` component rather than adding an external chart library, which allowed me to display weight trends without introducing additional dependencies. Although using an existing chart library could provide more advanced features, the custom component was sufficient for the application's requirements. These design decisions helped me balance functionality, maintainability, security, and application complexity.

## 3. Course Outcomes and Enhancement Plan

The enhancements align with the three course outcomes I identified in my Module One enhancement plan. For Course Outcome 3, I improved the application's computing functionality through input validation, weight-change calculations, and progress visualization. For Course Outcome 4, I demonstrated software engineering skills by creating reusable Java classes, improving code organization, and using unit testing to check the application's functionality. For Course Outcome 5, I strengthened account security through password hashing, improved login validation, and safer database upgrades.

I was able to complete the main improvements described in my original enhancement plan without changing the selected artifact or the course outcomes. I also expanded the security improvements after identifying weaknesses in the original password storage. To verify my work, I built and ran the enhanced application using Android Studio and the Pixel 8 emulator. I tested the application's features and ran two JUnit test classes, `WeightEntryValidatorTest` and `PasswordSecurityTest`. During my initial milestone testing, all eight enhancement-specific unit tests passed with no failures. Although the application is working, I understand that additional testing and improvements may still be needed before it would be suitable for professional use.

During Module Seven, I addressed my instructor's feedback by expanding the testing coverage for authentication and validation edge cases. I added four additional tests to `PasswordSecurityTest.java` and three additional tests to `WeightEntryValidatorTest.java`, increasing the number of enhancement-specific unit tests from eight to fifteen. The additional tests covered empty and null credentials, legacy short passwords, invalid password hash parameters, malformed encoded credentials, weight boundaries, leap-year dates, and unchanged weight calculations. I ran the complete local unit test suite using Gradle, and all sixteen tests, including the original example test, passed successfully with zero failures, errors, or skipped tests.

I also successfully built and installed both the original and enhanced Android applications on the Pixel 8 emulator. I installed the enhanced application over the existing installation without clearing the application data. Additional testing verified account authentication, minimum password length requirements, weight history, goal information, weight-change calculations, progress visualization, invalid weight rejection, and weight entry editing. Using Android Studio's Database Inspector, I confirmed that the inspected SQLite database was using version two and that all eight user accounts had credentials matching the expected PBKDF2 hash format. These results provided additional evidence that the enhanced application continued to function while improving account security and protecting existing information.

Based on the completed enhancements and final testing results, I believe I fully met Course Outcomes 3, 4, and 5 as identified in my original enhancement plan. I demonstrated problem-solving through improved validation and weight calculations, applied software engineering practices through reusable components and expanded testing, and strengthened my security mindset through secure password handling and safer database upgrades. The remaining course outcomes were not the primary focus of this enhancement and are addressed through other components of my ePortfolio.

## 4. Reflection on the Enhancement Process

Working on this enhancement taught me the importance of reviewing existing code before making changes. One challenge was improving the application without breaking existing functionality. Understanding how the activities, database, and Java classes worked together helped me improve code organization and maintainability.

I also learned the importance of testing and protecting existing data. During milestone testing, I improved password security while preserving access to my original account and weight records. My instructor's feedback encouraged me to expand testing during Module Seven. Automated unit tests, emulator testing, and database inspection helped me evaluate the application's functionality and security.

In the future, I would like to implement automated database migration tests, improve SQLite data protection, and review deprecated Android APIs. This enhancement strengthened my skills in troubleshooting, software maintenance, testing, and secure coding, which I plan to apply in my future software engineering career.

---

## Project Files and Documentation

- [View Original WeightTracker Artifact](https://github.com/jcfloridadev/jcfloridadev.github.io/tree/main/CS-360%20WeightTracker/CS360_Original_WeightTracker)
- [View Enhanced WeightTracker Artifact](https://github.com/jcfloridadev/jcfloridadev.github.io/tree/main/CS-360%20WeightTracker/CS499_Enhanced_WeightTracker)
- [View Enhanced Project README](https://github.com/jcfloridadev/jcfloridadev.github.io/blob/main/CS-360%20WeightTracker/CS499_Enhanced_WeightTracker/README.md)
- [Download Enhancement Narrative (Word Document)](CS-360%20WeightTracker/CS%20499%20Final%20Project%20-%20Software%20Design%20and%20Engineering%20-%20Justin%20Carlo%20Florida.docx)

---

[Return to My ePortfolio](https://jcfloridadev.github.io/)
