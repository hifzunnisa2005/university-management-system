"""Interactive University Student Data Management System."""

from algorithms import (
    binary_search,
    bubble_sort,
    insertion_sort,
    linear_search,
    selection_sort,
)
from data_structures import LinkedList, Queue, Stack
from department_graph import DepartmentGraph
from student_database import StudentDatabase


PASS_MARK = 50


def read_text(prompt):
    while True:
        value = input(prompt).strip()
        if value:
            return value
        print("Please enter a value.")


def read_integer(prompt, minimum=None, maximum=None):
    while True:
        try:
            value = int(input(prompt).strip())
        except ValueError:
            print("Please enter a whole number.")
            continue
        if minimum is not None and value < minimum:
            print("Enter a number no smaller than {}.".format(minimum))
            continue
        if maximum is not None and value > maximum:
            print("Enter a number no greater than {}.".format(maximum))
            continue
        return value


def print_student(student):
    print(
        "Registration: {registration_number} | Name: {name} | Age: {age} | "
        "Department: {department} | Semester: {semester} | Marks: {marks}".format(
            **student
        )
    )


def read_student(registration_number=None):
    if registration_number is None:
        registration_number = read_text("Registration number: ").upper()
    return {
        "registration_number": registration_number,
        "name": read_text("Student name: "),
        "age": read_integer("Age (15-100): ", 15, 100),
        "department": read_text("Department: "),
        "semester": read_integer("Semester (1-8): ", 1, 8),
        "marks": read_integer("Marks (0-100): ", 0, 100),
    }


def show_students(database):
    students = database.all_students()
    if not students:
        print("There are no student records.")
        return
    print("\nStudent records:")
    for student in students:
        print_student(student)


def add_student(database, departments, graph):
    student = read_student()
    if not database.add_student(student):
        print("A student with that registration number already exists.")
        return
    departments.add(student["department"])
    graph.add_department(student["department"])
    print("Student added.")


def search_student(database, history):
    registration_number = read_text("Registration number to search: ").upper()
    student = database.get_student(registration_number)
    if student is None:
        print("Student not found.")
        return
    print_student(student)
    history.push(registration_number)


def update_student(database, departments, graph):
    registration_number = read_text("Registration number to update: ").upper()
    student = database.get_student(registration_number)
    if student is None:
        print("Student not found.")
        return

    fields = {
        "1": "name",
        "2": "age",
        "3": "department",
        "4": "semester",
        "5": "marks",
    }
    print("1. Name  2. Age  3. Department  4. Semester  5. Marks")
    field_choice = read_text("Choose a field to update: ")
    if field_choice not in fields:
        print("Invalid field choice.")
        return

    field = fields[field_choice]
    if field == "age":
        value = read_integer("New age (15-100): ", 15, 100)
    elif field == "semester":
        value = read_integer("New semester (1-8): ", 1, 8)
    elif field == "marks":
        value = read_integer("New marks (0-100): ", 0, 100)
    else:
        value = read_text("New {}: ".format(field))

    database.update_student(registration_number, field, value)
    if field == "department":
        departments.add(value)
        graph.add_department(value)
    print("Student information updated.")


def delete_student(database):
    registration_number = read_text("Registration number to delete: ").upper()
    student = database.delete_student(registration_number)
    if student is None:
        print("Student not found.")
        return
    print("Student deleted.")


def manage_departments(database, departments, graph):
    while True:
        print("\nDEPARTMENT MANAGEMENT")
        print("1. Display unique departments")
        print("2. Add a department")
        print("3. Remove a department")
        print("4. Find common departments between two groups")
        print("5. Count departments")
        print("0. Return to main menu")
        choice = read_text("Choose an option: ")

        if choice == "1":
            if departments:
                for department in sorted(departments):
                    print(department)
            else:
                print("There are no departments.")
        elif choice == "2":
            department = read_text("Department name to add: ")
            if department in departments:
                print("That department is already listed.")
            else:
                departments.add(department)
                graph.add_department(department)
                print("Department added.")
        elif choice == "3":
            department = read_text("Department name to remove: ")
            if department not in departments:
                print("Department not found.")
            elif any(
                student["department"] == department
                for student in database.all_students()
            ):
                print("Cannot remove a department that still has students.")
            else:
                departments.remove(department)
                graph.remove_department(department)
                print("Department removed.")
        elif choice == "4":
            first = read_department_group("Enter first group (comma-separated): ")
            second = read_department_group("Enter second group (comma-separated): ")
            common = first.intersection(second)
            print("Common departments:", sorted(common) if common else "None")
        elif choice == "5":
            print("Number of departments:", len(departments))
        elif choice == "0":
            return
        else:
            print("Invalid choice.")


def read_department_group(prompt):
    values = read_text(prompt)
    return {item.strip() for item in values.split(",") if item.strip()}


def admission_menu(admission_queue):
    request = read_text("Student registration number for admission: ").upper()
    admission_queue.enqueue(request)
    print("Admission request added to the queue.")


def process_admission(admission_queue, completed):
    if admission_queue.is_empty():
        print("There are no pending admission requests.")
        return
    request = admission_queue.dequeue()
    completed.insert_end(request)
    print("Processed admission request for {}.".format(request))


def show_admission_queue(admission_queue):
    requests = admission_queue.display()
    if requests:
        print("Pending requests:", " -> ".join(requests))
    else:
        print("The admission queue is empty.")
    if not admission_queue.is_empty():
        print("Next request:", admission_queue.front())


def show_history(history):
    records = history.display()
    if not records:
        print("No student records have been accessed.")
        return
    print("Access history (oldest to newest):", " -> ".join(records))
    print("Most recently accessed:", history.peek())


def remove_history(history):
    if history.is_empty():
        print("The history stack is empty.")
        return
    print("Removed recent history for {}.".format(history.pop()))


def analyze_performance(database):
    marks = database.marks()
    if not marks:
        print("There are no marks to analyze.")
        return
    passed = sum(1 for mark in marks if mark >= PASS_MARK)
    print("Average marks: {:.2f}".format(sum(marks) / len(marks)))
    print("Highest marks:", max(marks))
    print("Lowest marks:", min(marks))
    print("Passed students ({} or more): {}".format(PASS_MARK, passed))
    print("Failed students:", len(marks) - passed)
    print("Marks in ascending order:", sorted(marks))


def sort_marks(database):
    marks = database.marks()
    if not marks:
        print("There are no marks to sort.")
        return
    print("1. Bubble sort  2. Selection sort  3. Insertion sort")
    choice = read_text("Choose a sorting algorithm: ")
    sorters = {
        "1": bubble_sort,
        "2": selection_sort,
        "3": insertion_sort,
    }
    sorter = sorters.get(choice)
    if sorter is None:
        print("Invalid sorting choice.")
        return
    result = sorter(marks)
    direction = read_text("Order (A for ascending, D for descending): ").upper()
    if direction == "D":
        result.reverse()
    elif direction != "A":
        print("Invalid order. Showing ascending order.")
    print("Sorted marks:", result)


def search_marks(database, use_binary_search):
    marks = database.marks()
    if not marks:
        print("There are no marks to search.")
        return
    target = read_integer("Marks value to search (0-100): ", 0, 100)
    if use_binary_search:
        values = sorted(marks)
        index = binary_search(values, target)
        search_name = "Binary"
    else:
        values = marks
        index = linear_search(values, target)
        search_name = "Linear"
    if index == -1:
        print("{} search: marks not found.".format(search_name))
    else:
        print(
            "{} search: found {} at index {}{}.".format(
                search_name,
                target,
                index,
                " in the sorted list" if use_binary_search else "",
            )
        )


def manage_completed_list(completed):
    while True:
        print("\nCOMPLETED ADMISSIONS LINKED LIST")
        print("1. Display completed students")
        print("2. Insert at beginning")
        print("3. Insert at end")
        print("4. Search registration number")
        print("5. Count students")
        print("0. Return to main menu")
        choice = read_text("Choose an option: ")
        if choice == "1":
            values = completed.display()
            print(" -> ".join(values) if values else "The list is empty.")
        elif choice == "2":
            completed.insert_beginning(
                read_text("Registration number: ").upper()
            )
            print("Student added at the beginning.")
        elif choice == "3":
            completed.insert_end(read_text("Registration number: ").upper())
            print("Student added at the end.")
        elif choice == "4":
            registration_number = read_text("Registration number to search: ").upper()
            print(
                "Student is in the list."
                if completed.search(registration_number)
                else "Student is not in the list."
            )
        elif choice == "5":
            print("Completed students:", completed.count())
        elif choice == "0":
            return
        else:
            print("Invalid choice.")


def manage_graph(graph):
    while True:
        print("\nDEPARTMENT GRAPH")
        print("1. Display graph")
        print("2. Add an undirected connection")
        print("0. Return to main menu")
        choice = read_text("Choose an option: ")
        if choice == "1":
            for department, neighbors in sorted(graph.display().items()):
                print("{}: {}".format(department, ", ".join(neighbors) or "No connections"))
        elif choice == "2":
            first = read_text("First department: ")
            second = read_text("Second department: ")
            try:
                graph.add_connection(first, second)
            except ValueError as error:
                print(error)
            else:
                print("Connection added.")
        elif choice == "0":
            return
        else:
            print("Invalid choice.")


def traverse_graph(graph, breadth_first):
    start = read_text("Starting department: ")
    try:
        if breadth_first:
            order = graph.breadth_first_search(start)
            print("BFS order:", " -> ".join(order))
        else:
            order = graph.depth_first_search(start)
            print("DFS order:", " -> ".join(order))
    except ValueError as error:
        print(error)


def print_main_menu():
    print("\n" + "=" * 44)
    print(" UNIVERSITY STUDENT MANAGEMENT SYSTEM")
    print("=" * 44)
    print("1. Add Student")
    print("2. Search Student")
    print("3. Update Student")
    print("4. Delete Student")
    print("5. Display All Students")
    print("6. Department Management")
    print("7. Add Admission Request")
    print("8. Process Admission Request")
    print("9. Display Admission Queue")
    print("10. View Student Access History")
    print("11. Remove Recent History")
    print("12. Analyze Student Performance")
    print("13. Sort Student Marks")
    print("14. Linear Search")
    print("15. Binary Search")
    print("16. Completed Admissions Linked List")
    print("17. Department Graph")
    print("18. Perform BFS")
    print("19. Perform DFS")
    print("20. Exit")


def main():
    database = StudentDatabase()
    departments = database.departments()
    graph = DepartmentGraph(departments)
    for first, second in (
        ("Computer Science", "Information Technology"),
        ("Computer Science", "Software Engineering"),
        ("Information Technology", "Electrical Engineering"),
        ("Software Engineering", "Business Administration"),
        ("Electrical Engineering", "Business Administration"),
    ):
        graph.add_connection(first, second)

    admission_queue = Queue()
    history = Stack()
    completed = LinkedList()

    while True:
        print_main_menu()
        choice = read_text("Enter your choice: ")
        if choice == "1":
            add_student(database, departments, graph)
        elif choice == "2":
            search_student(database, history)
        elif choice == "3":
            update_student(database, departments, graph)
        elif choice == "4":
            delete_student(database)
        elif choice == "5":
            show_students(database)
        elif choice == "6":
            manage_departments(database, departments, graph)
        elif choice == "7":
            admission_menu(admission_queue)
        elif choice == "8":
            process_admission(admission_queue, completed)
        elif choice == "9":
            show_admission_queue(admission_queue)
        elif choice == "10":
            show_history(history)
        elif choice == "11":
            remove_history(history)
        elif choice == "12":
            analyze_performance(database)
        elif choice == "13":
            sort_marks(database)
        elif choice == "14":
            search_marks(database, False)
        elif choice == "15":
            search_marks(database, True)
        elif choice == "16":
            manage_completed_list(completed)
        elif choice == "17":
            manage_graph(graph)
        elif choice == "18":
            traverse_graph(graph, True)
        elif choice == "19":
            traverse_graph(graph, False)
        elif choice == "20":
            print("Goodbye.")
            break
        else:
            print("Please choose a number from 1 to 20.")


if __name__ == "__main__":
    main()
