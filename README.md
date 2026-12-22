# University Student Management System

A beginner-friendly command-line solution to the comprehensive programming assignment in **DS_Day 03**. It uses only Python's standard library.

## Files and what each one does

1. `student_database.py` stores the 10 example student records in a dictionary and provides add, search, update, delete, department, and marks operations.
2. `data_structures.py` implements the stack, queue, and singly linked list classes.
3. `algorithms.py` implements linear search, binary search, bubble sort, selection sort, and insertion sort.
4. `department_graph.py` implements the department adjacency list and breadth-first/depth-first traversal.
5. `main.py` connects the modules, validates interactive input, and runs the menu.

## Step-by-step setup and run

1. Install Python 3 if it is not already installed.
2. Open a terminal in this `university_student_management` folder.
3. Run `python main.py` (on some Windows installations, use `py main.py`).
4. Choose a number from the menu. The system starts with 10 sample records so that searching, sorting, and analysis work immediately.
5. Use option 20 to exit.

## Data structures used

- **Dictionary:** student records keyed by registration number.
- **Set:** unique department names; the department submenu also supports adding/removing a department, finding the intersection of two groups, and counting departments.
- **Queue:** admission requests in first-in, first-out order. Processing a request adds its registration number to the completed-admissions linked list.
- **Stack:** successfully searched student registration numbers in last-in, first-out order.
- **Singly linked list:** completed admissions, with insertion at either end, search, display, and count.
- **Adjacency-list graph:** undirected department connections, with BFS and DFS.
- **List:** student marks, searched linearly or with binary search and sorted with the three required algorithms.

Binary search sorts the marks first, because binary search only works correctly on sorted values. Its reported index is the index in that sorted list. The passing threshold is 50 marks.

## Notes

The sample records and all changes are held in memory while the program is running. They reset when the program exits. Saving and loading JSON files was listed as a bonus feature, so it is not included in this basic assignment solution.
