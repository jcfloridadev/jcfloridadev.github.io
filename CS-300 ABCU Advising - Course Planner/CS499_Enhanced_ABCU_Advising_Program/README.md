# ABCU Advising Assistance Program

Developer: Justin Carlo Florida

Course: CS-499 Computer Science Capstone

Enhancement Two: Algorithms and Data Structures

Final Project: Module Seven

## Project Overview

This project was originally developed for CS-300 using C++ and a binary search tree to organize course information and prerequisites. For my CS-499 enhancement, I added a directed graph, prerequisite cycle detection, topological sorting, and improved input validation.

For my final project submission and ePortfolio, I reviewed the source code and documentation while preserving the existing functionality and enhancements.

## Enhancements

- Directed prerequisite graph
- Depth-first search for cycle detection
- Topological sorting for recommended course ordering
- Improved CSV validation
- Duplicate course detection
- Missing prerequisite detection
- Improved menu and course search input handling
- Protection of existing course data when an invalid file is loaded

## Algorithm Efficiency

- Binary search tree search: O(h), depending on tree height
- Alphabetical course listing: O(n)
- Cycle detection: O((V + E) log V)
- Topological sorting: O((V + E) log V)

V represents the number of courses and E represents the number of prerequisite connections. The graph uses std::map to store course relationships.

## Testing

The program includes CSV files for testing valid course data, circular prerequisites, duplicate courses, missing prerequisites, invalid data, and empty files.

Two additional CSV files with 30 courses are included for final project testing.

During Module Seven, I successfully built and tested the enhanced application using Visual Studio in Windows 11. I tested the original eight-course dataset and two additional 30-course datasets to address instructor feedback. The program correctly detected circular prerequisites, generated valid course orders, rejected invalid CSV files, preserved previously loaded course records, and handled invalid menu inputs. All final functionality checks passed, and the program exited successfully without errors.

## How to Run

1. Open the project in Visual Studio.
2. Build and run the program.
3. Select option 1 to load the course CSV file.
4. Use the menu options to display courses, search for courses, check prerequisite cycles, and display a recommended course order.

## Course Outcomes

- CO3: Algorithm design and data structures
- CO4: Software development and testing