
# Databases

## CS-340: Grazioso Salvare Animal Rescue Dashboard

**Justin Carlo Florida**

CS-499 Computer Science Capstone  
Southern New Hampshire University  
December 2026

[Return to My ePortfolio](https://jcfloridadev.github.io/)

---

## 1. Artifact Description

For my Databases enhancement, I selected the Grazioso Salvare Animal Rescue Dashboard that I originally developed during Module Seven of CS-340: Client/Server Development at Southern New Hampshire University in August 2026. I revisited and enhanced this project during CS-499 in November 2026. I created the application using Python, MongoDB, and Dash to help identify animal shelter dogs that meet the requirements for different rescue training programs. The original dashboard allowed users to filter animal records by rescue category, view matching animals in an interactive table, examine breed distributions through a chart, and display animal locations on a map. I selected this artifact because it gave me an opportunity to improve how an application stores, retrieves, manages, and protects information while preserving its original purpose.

## 2. Justification for Inclusion and Enhancements

I included this artifact in my ePortfolio because I wanted to demonstrate my ability to improve database functionality, performance, and security. One of my first challenges was restoring the original project after losing access to the Codio environment used in CS-340. I recreated the development environment using Visual Studio Code and MongoDB Compass, then imported 173,775 records from the Austin Animal Center dataset. I created a separate collection named `animals_enhanced` so I could make improvements without changing the original imported records. I also standardized field names to match the Python application and converted animal ages from text into numeric weeks. The conversion successfully produced numeric ages for 173,756 records while identifying 19 records with missing or invalid age values.

I improved the original Create, Read, Update, and Delete (CRUD) module by adding stronger input validation, safer modification queries, and improved error handling. The enhanced module rejects invalid records and prevents unrestricted updates or deletions. I also created a compound MongoDB index using animal type and age in weeks to improve rescue candidate searches. During testing, the number of documents examined decreased from 173,775 to 51,686, while the measured execution time decreased from 72 milliseconds to 23 milliseconds. To improve database security, I configured a separate MongoDB server with authentication and role-based permissions. I created read-only and read/write accounts, verified that unauthorized operations were rejected, and connected the dashboard using the read-only account.

## 3. Course Outcomes and Enhancement Plan

These enhancements support the course outcomes I identified in my original enhancement plan. For Course Outcome 4, I demonstrated my ability to apply database programming techniques using Python, PyMongo, MongoDB, indexing, and query optimization. I improved how the application retrieves and manages animal records while maintaining its original functionality. For Course Outcome 5, I applied secure development practices by validating database operations, preventing unrestricted modifications, removing the need for hardcoded passwords, and implementing authentication with role-based access control. The query improvements also support Course Outcome 3 because I considered database indexing and the trade-offs involved in retrieving large amounts of information.

I completed the main database enhancements and tested them using Visual Studio Code, MongoDB Compass, and MongoDB Shell. All eight CRUD tests passed, including tests for invalid inputs and unsafe update or delete requests. I also verified that the secured database contained all 173,775 records and returned the expected 51,686 dogs for the age-based query. After connecting the dashboard to the secured database, I tested Water Rescue, Mountain or Wilderness Rescue, Disaster or Individual Tracking, and Reset. Each filter displayed matching animal records and updated the breed distribution chart. These results confirmed that the database improvements worked with the existing application.

During Module Seven, I reviewed the source code and documentation for my final project submission and ePortfolio. I retested the enhanced application, and all eight CRUD tests passed. I also verified that all four dashboard filters and text-based table filtering worked correctly. After testing, I confirmed that the database still contained 173,775 animal records and that no temporary test records remained. These results further support Course Outcomes 3, 4, and 5. Course Outcomes 1 and 2 were not the primary focus of this enhancement and are addressed more directly through other components of my ePortfolio.

## 4. Reflection on the Enhancement Process

This enhancement helped me understand how database design, performance, and security work together. One of my biggest challenges was rebuilding the project without the original Codio environment. I had to configure Python, restore MongoDB, and import a replacement dataset. The new data used different field names and stored animal ages as text, so I standardized the fields and converted ages into numeric weeks. This taught me the importance of checking data quality before using it in an application.

Another challenge was improving security without affecting my existing CS-465 project. I created a separate MongoDB server, configured user permissions, and verified that read-only access prevented unauthorized changes. The replacement dataset also lacked location coordinates, so I updated the dashboard to explain why the map was unavailable. Overall, I strengthened my understanding of database security, query optimization, and data validation while learning to test existing features after making changes.

After receiving positive feedback from my instructor on Milestone Four, I reviewed the project again to prepare it for my final submission. I updated the README and introductory code comments, removed old login credentials from the original notebook copies, and retested the enhanced application. I kept the existing database enhancements and functionality unchanged. This final review helped me understand the importance of testing, documentation, and security before presenting a completed project to others.

---

## Project Files and Documentation

- [View Original Grazioso Salvare Artifact](https://github.com/jcfloridadev/jcfloridadev.github.io/tree/main/CS-340%20Grazioso%20Salvare/CS340_Original_Grazioso_Salvare)
- [View Enhanced Grazioso Salvare Artifact](https://github.com/jcfloridadev/jcfloridadev.github.io/tree/main/CS-340%20Grazioso%20Salvare/CS499_Enhanced_Grazioso_Salvare)
- [View Enhanced Project README](https://github.com/jcfloridadev/jcfloridadev.github.io/blob/main/CS-340%20Grazioso%20Salvare/CS499_Enhanced_Grazioso_Salvare/README.md)
- [Download Enhancement Narrative (Word Document)](CS-340%20Grazioso%20Salvare/CS%20499%20Final%20Project%20-%20Databases%20-%20Justin%20Carlo%20Florida.docx)

---

[Return to My ePortfolio](https://jcfloridadev.github.io/)
