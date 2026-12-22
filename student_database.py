"""Student records and department-related data."""


STARTING_STUDENTS = [
    {"registration_number": "CS001", "name": "Ali Khan", "age": 20, "department": "Computer Science", "semester": 3, "marks": 86},
    {"registration_number": "CS002", "name": "Sara Ahmed", "age": 21, "department": "Computer Science", "semester": 4, "marks": 92},
    {"registration_number": "IT001", "name": "Usman Malik", "age": 19, "department": "Information Technology", "semester": 2, "marks": 74},
    {"registration_number": "IT002", "name": "Ayesha Noor", "age": 22, "department": "Information Technology", "semester": 5, "marks": 67},
    {"registration_number": "SE001", "name": "Hamza Ali", "age": 20, "department": "Software Engineering", "semester": 3, "marks": 81},
    {"registration_number": "SE002", "name": "Mina Iqbal", "age": 21, "department": "Software Engineering", "semester": 4, "marks": 58},
    {"registration_number": "EE001", "name": "Bilal Hussain", "age": 23, "department": "Electrical Engineering", "semester": 6, "marks": 77},
    {"registration_number": "EE002", "name": "Zara Sheikh", "age": 19, "department": "Electrical Engineering", "semester": 2, "marks": 49},
    {"registration_number": "BA001", "name": "Omar Raza", "age": 22, "department": "Business Administration", "semester": 5, "marks": 89},
    {"registration_number": "BA002", "name": "Hira Javed", "age": 20, "department": "Business Administration", "semester": 3, "marks": 72},
]


class StudentDatabase:
    """Stores student dictionaries, keyed by their unique registration number."""

    def __init__(self):
        self.students = {
            student["registration_number"]: student.copy()
            for student in STARTING_STUDENTS
        }

    def add_student(self, student):
        registration_number = student["registration_number"]
        if registration_number in self.students:
            return False
        self.students[registration_number] = student.copy()
        return True

    def get_student(self, registration_number):
        return self.students.get(registration_number)

    def update_student(self, registration_number, field, value):
        student = self.get_student(registration_number)
        if student is None:
            return False
        student[field] = value
        return True

    def delete_student(self, registration_number):
        return self.students.pop(registration_number, None)

    def all_students(self):
        return list(self.students.values())

    def departments(self):
        return {student["department"] for student in self.students.values()}

    def marks(self):
        return [student["marks"] for student in self.students.values()]
