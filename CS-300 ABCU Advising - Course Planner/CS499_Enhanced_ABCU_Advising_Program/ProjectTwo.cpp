//============================================================================
// Name        : ProjectTwo.cpp
// Author      : Justin Carlo Florida
// Description : CS 300 Project Two ABCU Advising Program
// CS 499      : Capstone Enhancement Two - Algorithms and Data Structures
// Enhancements: Added prerequisite graph, cycle detection, course ordering,
//               stronger CSV validation, and safer input handling.
//
// Module Seven: Final Project Submission and ePortfolio Preparation
// Final documentation review: preserve the approved enhancement and clarify its purpose.
//
// Note        : Original CS 300 course search and binary search tree are kept.
//============================================================================

#include <iostream>
#include <fstream>
#include <sstream>
#include <string>
#include <vector>
#include <algorithm>
#include <limits>  // Added for CS499: handle invalid menu input.
#include <map>     // Added for CS499: store course prerequisite connections.
#include <set>     // Added for CS499: detect duplicate course numbers.

using namespace std;

struct Course {
    string courseNumber;
    string courseTitle;
    vector<string> prerequisites;
};

struct Node {
    Course course;
    Node* left;
    Node* right;

    Node(Course aCourse) {
        course = aCourse;
        left = nullptr;
        right = nullptr;
    }
};

class BinarySearchTree {
private:
    Node* root;

    void addNode(Node* node, Course course) {
        if (course.courseNumber < node->course.courseNumber) {
            if (node->left == nullptr) {
                node->left = new Node(course);
            }
            else {
                addNode(node->left, course);
            }
        }
        else {
            if (node->right == nullptr) {
                node->right = new Node(course);
            }
            else {
                addNode(node->right, course);
            }
        }
    }

    void inOrder(Node* node) {
        if (node == nullptr) {
            return;
        }

        inOrder(node->left);
        cout << node->course.courseNumber << ", " << node->course.courseTitle << endl;
        inOrder(node->right);
    }

    void deleteTree(Node* node) {
        if (node == nullptr) {
            return;
        }

        deleteTree(node->left);
        deleteTree(node->right);
        delete node;
    }

public:
    BinarySearchTree() {
        root = nullptr;
    }

    ~BinarySearchTree() {
        deleteTree(root);
    }

    // Added for CS499: clear the old tree before loading new course data.
    void Clear() {
        deleteTree(root);
        root = nullptr;
    }

    void Insert(Course course) {
        if (root == nullptr) {
            root = new Node(course);
        }
        else {
            addNode(root, course);
        }
    }

    // Added for CS-499 final review: Document search time complexity.
    // Time complexity: O(h), where h is the tree height.
    // O(log n) when balanced and O(n) in the worst case.
    Course Search(string courseNumber) {
        Node* current = root;

        while (current != nullptr) {
            if (current->course.courseNumber == courseNumber) {
                return current->course;
            }

            if (courseNumber < current->course.courseNumber) {
                current = current->left;
            }
            else {
                current = current->right;
            }
        }

        Course course;
        return course;
    }

    // Added for CS-499 final review: Document traversal time complexity.
    // Time complexity: O(n), since each course is visited once.
    void InOrder() {
        inOrder(root);
    }
};

// Added for CS499: store course prerequisites using a directed graph.
class CourseGraph {

private:
    map<string, vector<string>> prerequisites; // Added for CS499: map courses to their prerequisites.

    // Added for CS499: use depth-first search to find prerequisite cycles.
    bool detectCycle(const string& course, map<string, int>& state) {

        state[course] = 1;

        for (const string& prereq : prerequisites.at(course)) {

            // Added for CS499: skip unknown prerequisites as a safety check.
            if (prerequisites.find(prereq) == prerequisites.end()) {
                continue;
            }

            // A course we are still examining means a cycle.
            if (state[prereq] == 1) {
                return true;
            }

            // Check prerequisites that have not been visited.
            if (state[prereq] == 0) {
                if (detectCycle(prereq, state)) {
                    return true;
                }
            }
        }

        state[course] = 2;
        return false;
    }


    // Added for CS499: visit prerequisites first to create a valid course order.
    void visitCourse(const string& course, map<string, bool>& visited, vector<string>& order) {

        visited[course] = true;

        for (const string& prereq : prerequisites.at(course)) {
            if (prerequisites.find(prereq) != prerequisites.end()
                && !visited[prereq]) {
                visitCourse(prereq, visited, order);
            }
        }

        order.push_back(course);
    }

public:
    // Added for CS499: clear old graph data before reloading courses.
    void Clear() {
        prerequisites.clear();
    }

    // Added for CS499: connect each course to its prerequisites.
    void AddCourse(const Course& course) {
        vector<string> validPrerequisites;

        for (const string& prereq : course.prerequisites) {

            // Updated for CS499: remove extra spaces from prerequisite course numbers.
            size_t start = prereq.find_first_not_of(" \t\r\n");
            if (start == string::npos) {
                continue;
            }

            size_t end = prereq.find_last_not_of(" \t\r\n");

            string cleanPrereq = prereq.substr(start, end - start + 1);

            validPrerequisites.push_back(cleanPrereq);
        }

        prerequisites[course.courseNumber] = validPrerequisites;
    }


    // Added for CS499: display all course prerequisite connections.
    void PrintConnections() {
        cout << "\nCourse Prerequisite Graph:" << endl;

        for (const auto& entry : prerequisites) {
            cout << entry.first << " requires: ";

            if (entry.second.empty()) {
                cout << "None";
            }
            else {
                for (size_t i = 0; i < entry.second.size(); i++) {
                    cout << entry.second[i];

                    if (i + 1 < entry.second.size()) {
                        cout << ", ";
                    }
                }
            }

            cout << endl;
        }
    }


    // Added for CS499: check the entire graph for prerequisite cycles.
    // Updated for CS-499 final review: Document algorithm efficiency.
    // Time complexity: O((V + E) log V) using std::map.
    // V represents courses and E represents prerequisite connections.
    bool HasCycle() {
        map<string, int> state;

        for (const auto& entry : prerequisites) {
            if (state[entry.first] == 0) {
                if (detectCycle(entry.first, state)) {
                    return true;
                }
            }
        }

        return false;
    }

    // Added for CS499: display a course order using topological sorting.
    // Updated for CS-499 final review: Document algorithm efficiency.
    // Time complexity: O((V + E) log V) using std::map.
    // Prerequisites are visited before their dependent courses.
    void PrintCourseOrder() {

        if (prerequisites.empty()) {
            cout << "No course data loaded." << endl;
            return;
        }

        // A valid course order is impossible if a cycle exists.
        if (HasCycle()) {
            cout << "Cannot create a course order. "
                << "A prerequisite cycle was detected!" << endl;
            return;
        }

        // Check for prerequisites missing from the course list.
        for (const auto& entry : prerequisites) {
            for (const string& prereq : entry.second) {
                if (prerequisites.find(prereq) == prerequisites.end()) {
                    cout << "Cannot create a course order. "
                        << "Missing prerequisite: " << prereq
                        << " for " << entry.first << endl;
                    return;
                }
            }
        }

        map<string, bool> visited;
        vector<string> order;

        for (const auto& entry : prerequisites) {
            if (!visited[entry.first]) {
                visitCourse(entry.first, visited, order);
            }
        }

        cout << "\nRecommended Course Order:" << endl;

        for (size_t i = 0; i < order.size(); i++) {
            cout << i + 1 << ". " << order[i] << endl;
        }
    }
};


// Converts course input to uppercase so searches are not case-sensitive.
string toUpperCase(string input) {
    transform(input.begin(), input.end(), input.begin(), ::toupper);
    return input;
}

// Added for CS499: remove extra spaces from CSV fields and course searches.
string trimCourseField(const string& text) {
    size_t start = text.find_first_not_of(" \t\r\n");

    if (start == string::npos) {
        return "";
    }

    size_t end = text.find_last_not_of(" \t\r\n");

    return text.substr(start, end - start + 1);
}

vector<string> splitLine(string line) {
    vector<string> tokens;
    string token;
    stringstream ss(line);

    while (getline(ss, token, ',')) {
        tokens.push_back(token);
    }

    return tokens;
}

// Updated for CS499: validate course data before loading the tree and graph.
bool loadCourses(string fileName, BinarySearchTree* courseTree, CourseGraph* courseGraph) {

    ifstream file(fileName);

    if (!file.is_open()) {
        cout << "Error: Could not open file." << endl;
        return false;
    }

    vector<Course> courses;
    set<string> courseNumbers; // Added for CS499: track unique course numbers.

    string line;
    int lineNumber = 0;

    // Updated for CS499: check CSV data before loading courses.
    while (getline(file, line)) {
        lineNumber++;

        if (trimCourseField(line).empty()) {
            continue;
        }

        vector<string> tokens = splitLine(line);

        if (tokens.size() < 2) {
            cout << "Error: Invalid data on line "
                << lineNumber << "." << endl;
            return false;
        }

        Course course;
        course.courseNumber =
            toUpperCase(trimCourseField(tokens[0]));
        course.courseTitle = trimCourseField(tokens[1]);

        // Added for CS499: reject missing course numbers or titles.
        if (course.courseNumber.empty() ||
            course.courseTitle.empty()) {
            cout << "Error: Missing course number or title on line "
                << lineNumber << "." << endl;
            return false;
        }

        // Added for CS499: reject duplicate course numbers.
        if (!courseNumbers.insert(course.courseNumber).second) {
            cout << "Error: Duplicate course "
                << course.courseNumber << "." << endl;
            return false;
        }

        // Updated for CS499: clean prerequisite course numbers.
        for (size_t i = 2; i < tokens.size(); i++) {
            string prereq =
                toUpperCase(trimCourseField(tokens[i]));

            // Added for CS499: ignore empty prerequisite fields.
            if (!prereq.empty()) {
                course.prerequisites.push_back(prereq);
            }
        }

        courses.push_back(course);
    }

    // Added for CS499: reject empty CSV files.
    if (courses.empty()) {
        cout << "Error: The CSV file is empty." << endl;
        return false;
    }

    // Added for CS499: check for missing prerequisites.
    for (const Course& course : courses) {
        for (const string& prereq : course.prerequisites) {
            if (courseNumbers.find(prereq) ==
                courseNumbers.end()) {

                cout << "Error: Missing prerequisite "
                    << prereq << " for "
                    << course.courseNumber << "." << endl;
                return false;
            }
        }
    }

    // Updated for CS499: replace existing data only after validation.
    courseTree->Clear();
    courseGraph->Clear();

    for (const Course& course : courses) {
        courseTree->Insert(course);
        courseGraph->AddCourse(course);
    }

    cout << "Data loaded successfully." << endl;
    return true;
}

// Prints one course and its prerequisites.
void printCourseInformation(BinarySearchTree* courseTree, string courseNumber) {
    courseNumber = toUpperCase(trimCourseField(courseNumber)); // Updated for CS499: ignore spaces and capitalization.

    Course course = courseTree->Search(courseNumber);

    if (course.courseNumber.empty()) {
        cout << "Course not found." << endl;
        return;
    }

    cout << course.courseNumber << ", " << course.courseTitle << endl;

    if (course.prerequisites.empty()) {
        cout << "Prerequisites: None" << endl;
    }
    else {
        cout << "Prerequisites: ";

        for (unsigned int i = 0; i < course.prerequisites.size(); i++) {
            cout << course.prerequisites[i];

            if (i < course.prerequisites.size() - 1) {
                cout << ", ";
            }
        }

        cout << endl;
    }
}

int main() {
    BinarySearchTree* courseTree = new BinarySearchTree();
    CourseGraph courseGraph; // Added for CS499: manage prerequisite relationships.
    bool dataLoaded = false;
    int choice = 0;
    string fileName;
    string courseNumber;

    cout << "Welcome to the course planner." << endl;

    while (choice != 9) {
        cout << endl;
        cout << "1. Load Data Structure." << endl;
        cout << "2. Print Course List." << endl;
        cout << "3. Print Course." << endl;
        cout << "4. Print Prerequisite Graph." << endl;        // Added for CS499: display graph.
        cout << "5. Check Prerequisite Cycles." << endl;        // Added for CS499: detect cycles.
        cout << "6. Print Recommended Course Order." << endl;  // Added for CS499: topological sorting.
        cout << "9. Exit" << endl;
        cout << "What would you like to do? ";

        // Updated for CS499: handle invalid menu input and end-of-file safely.
        if (!(cin >> choice)) {
            if (cin.eof()) {
                break;
            }

            cin.clear();
            cin.ignore(numeric_limits<streamsize>::max(), '\n');
            cout << "Invalid input. Please enter a menu number." << endl;
            continue;
        }

        switch (choice) {
        case 1:
            cout << "Enter the file name: ";
            cin.ignore(numeric_limits<streamsize>::max(), '\n');
            getline(cin, fileName);

            // Updated for CS499: keep existing valid data when a new file fails to load.
            if(loadCourses(fileName, courseTree, &courseGraph)) {
                dataLoaded = true;
            }
            break;

        case 2:
            if (!dataLoaded) {
                cout << "Please load the data structure first." << endl;
            }
            else {
                cout << "Here is a sample schedule:" << endl;
                courseTree->InOrder();
            }
            break;

        case 3:
            if (!dataLoaded) {
                cout << "Please load the data structure first." << endl;
            }
            else {
                cout << "What course do you want to know about? ";
                cin.ignore(numeric_limits<streamsize>::max(), '\n');
                getline(cin, courseNumber); // Updated for CS499: allow spaces in course searches.
                printCourseInformation(courseTree, courseNumber);
            }
            break;
        
        // Added for CS499: display the prerequisite graph.
        case 4:
            if (!dataLoaded) {
                cout << "Please load the data structure first." << endl;
            }
            else {
                courseGraph.PrintConnections();
            }
            break;

        // Added for CS499: check for circular course prerequisites.
        case 5:
            if (!dataLoaded) {
                cout << "Please load the data structure first." << endl;
            }
            else if (courseGraph.HasCycle()) {
                cout << "Warning: A prerequisite cycle was detected!" << endl;
            }
            else {
                cout << "No prerequisite cycles found." << endl;
            }
            break;

        // Added for CS499: display a valid course order using topological sorting.
        case 6:
            if (!dataLoaded) {
                cout << "Please load the data structure first." << endl;
            }
            else {
                courseGraph.PrintCourseOrder();
            }
            break;

        case 9:
            cout << "\n=====================================================" << endl;
            cout << "\nThank you for using the ABCU Course Planner!" << endl;
            cout << "Developer: Justin Carlo Florida" << endl;
            break;

        default:
            cout << choice << " is not a valid option." << endl;
            break;
        }
    }

    delete courseTree;

    return 0;
}