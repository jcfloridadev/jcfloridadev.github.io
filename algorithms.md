
# Algorithms and Data Structures

## CS-300: ABCU Advising Assistance Program

**Justin Carlo Florida**

CS-499 Computer Science Capstone  
Southern New Hampshire University  
December 2026

[Return to My ePortfolio](https://jcfloridadev.github.io/)

---

## 1. Artifact Description

For my Algorithms and Data Structures enhancement, I selected the ABCU Advising Assistance Program that I originally developed in June 2026 for CS-300: Data Structures and Algorithms at Southern New Hampshire University. I wrote the program in C++ to help academic advisors look up courses and their prerequisites. I completed the CS-499 enhancement in November 2026 and conducted my final review, documentation updates, and additional testing in December 2026 for my final project submission and ePortfolio. The original version used a binary search tree to store course information, display an alphabetical course list, and search for a specific course. I chose this artifact because it gave me a working project that I could extend with more advanced algorithms without removing the features I had already built.

## 2. Justification for Inclusion and Enhancements

I selected this program for my ePortfolio because I wanted to demonstrate how data structures can help organize courses and manage prerequisite requirements. The original binary search tree could organize courses and find individual records, but it did not examine relationships among prerequisites. For my CS-499 enhancement, I added a directed graph using a map of course numbers and prerequisite lists. I also added a menu option that displays these connections so an advisor can see which courses depend on others.

I added depth-first search to detect circular prerequisites. A cycle would make it impossible to complete the required courses in a valid order. I then added a depth-first search approach to topological sorting, which visits prerequisites before placing each course in a recommended order. The program refuses to generate an order when a cycle is detected. I also strengthened CSV validation so the program rejects duplicate course numbers, missing titles, unknown prerequisites, and empty files. Input handling now accepts course numbers with extra spaces or lowercase letters, and a failed file load does not erase previously loaded valid data. For my final project, I also documented the time complexity of the algorithms in my source code. The binary search tree has a search complexity of `O(h)`, where h represents the height of the tree. Searching takes `O(log n)` when the tree is balanced and `O(n)` in the worst case. The in-order traversal takes `O(n)` because each course is visited once. Cycle detection and topological sorting have a time complexity of `O((V + E) log V)` in my implementation because I used `std::map` to store prerequisite relationships and track visited courses. V represents the number of courses, and E represents the number of prerequisite connections. This helped me better understand the efficiency and trade-offs of the data structures I selected.

## 3. Course Outcomes and Enhancement Plan

These changes support the course outcomes I identified in my original enhancement plan. For Course Outcome 3, I applied algorithmic principles by combining the existing binary search tree with a directed graph, cycle detection, and topological sorting. I considered how each structure serves a different purpose. The tree is useful for organizing and searching course records, while the graph is better suited for checking prerequisite relationships. For Course Outcome 4, I used C++ standard library containers, file handling, input validation, and testing to improve the reliability and functionality of the application.

I completed the main algorithm and data structure enhancements in my plan and tested them in Visual Studio. I verified that all eight courses appeared in an order that followed their prerequisite requirements. I also tested a modified CSV file containing circular prerequisites and confirmed that the program detected the cycle and prevented an invalid course order. Additional testing included duplicate records, missing prerequisites, incomplete data, and empty CSV files. After attempting to load invalid data, I confirmed that the original courses could still be listed and searched. The program compiled and ran successfully during my initial milestone testing.

During Module Seven, I addressed my instructor's feedback by testing larger and more complicated prerequisite graphs. I created two additional CSV test files containing 30 courses each and tested them using Visual Studio in Windows 11. The first dataset contained multiple prerequisite relationships without circular dependencies. The program successfully loaded and displayed all 30 courses, reported no prerequisite cycles, and generated a valid recommended course order. The second dataset contained an intentional circular prerequisite, which the program successfully detected before preventing an invalid course order.

I also repeated the input validation tests for duplicate courses, empty CSV files, missing course information, and missing prerequisites. The program rejected each invalid file and preserved all 30 previously loaded course records. Invalid menu inputs were also handled correctly, and the program exited successfully with an exit code of 0. I updated the source code comments and README documentation to reflect the final review and testing results for my ePortfolio.

Based on the completed enhancements and final testing results, I believe I fully met Course Outcomes 3 and 4 as identified in my original enhancement plan. I demonstrated algorithmic principles, evaluated data structure trade-offs, and applied appropriate software development tools and testing practices to improve the application. The remaining course outcomes were not the primary focus of this enhancement and are addressed through other components of my ePortfolio.

## 4. Reflection on the Enhancement Process

This enhancement helped me understand why choosing the right data structure matters. At first, the binary search tree seemed sufficient because it could store and retrieve all eight courses. After adding the graph, I could see that finding a course and understanding its dependencies are two different problems. One challenge occurred when my cycle detection test incorrectly reported that no cycle existed. I traced the issue to an extra space before a prerequisite course number in the test file. After cleaning the input values, the program detected the cycle correctly.

Another challenge was making sure that new validation rules did not break the original features. I tested valid and invalid files, reloaded course data, and checked the alphabetical list and individual course searches. I learned to test not only whether a new feature works, but also whether the existing program still works after a change. Overall, this enhancement strengthened my understanding of graphs, recursive algorithms, and careful input validation. These are skills I can apply in future software development projects. My instructor's feedback also encouraged me to look beyond the original eight-course dataset. Testing the two additional 30-course datasets during Module Seven gave me more confidence in the reliability of my algorithms when handling more complicated prerequisite relationships. I also learned the importance of documenting algorithm efficiency so that other developers can understand the reasoning behind my implementation. In the future, I would like to explore self-balancing binary search trees and test the application with even larger datasets. Overall, this final review helped me understand that software development involves not only implementing new features but also testing, documenting, and maintaining existing functionality.

---

## Project Files and Documentation

- [View Original ABCU Advising Artifact](https://github.com/jcfloridadev/jcfloridadev.github.io/tree/main/CS-300%20ABCU%20Advising%20-%20Course%20Planner/CS300_Original_ABCU_Advising_Program)
- [View Enhanced ABCU Advising Artifact](https://github.com/jcfloridadev/jcfloridadev.github.io/tree/main/CS-300%20ABCU%20Advising%20-%20Course%20Planner/CS499_Enhanced_ABCU_Advising_Program)
- [View Enhanced Project README](https://github.com/jcfloridadev/jcfloridadev.github.io/blob/main/CS-300%20ABCU%20Advising%20-%20Course%20Planner/CS499_Enhanced_ABCU_Advising_Program/README.md)
- [Download Enhancement Narrative (Word Document)](CS-300%20ABCU%20Advising%20-%20Course%20Planner/CS%20499%20Final%20Project%20-%20Algorithms%20and%20Data%20Structures%20-%20Justin%20Carlo%20Florida.docx)

---

[Return to My ePortfolio](https://jcfloridadev.github.io/)
