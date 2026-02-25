# Academic Information Management System (AIMS)
# Makerere University
# Compatible with Python 3

class Student:
    total_students = 0
    next_id = 1

    def __init__(self, full_name, registration_number, student_number):
        self.full_name = full_name
        self.registration_number = registration_number
        self.student_number = student_number
        self.id_number = Student.next_id
        Student.next_id += 1
        Student.total_students += 1
        self.university = "Makerere"
        self.college = None
        self.department = None

    def edit_registration_number(self, new_reg_no):
        self.registration_number = new_reg_no

    def print_statement(self):
        print(f"Name: {self.full_name}")
        print(f"University: {self.university}")
        print(f"College: {self.college}")
        print(f"Reg No: {self.registration_number}")
        print(f"Student No: {self.student_number}")
        if self.department:
            print(f"Department: {self.department}")
        print(f"ID No: {self.id_number}")
        print(f"Total Students: {Student.total_students}")
        print("-" * 40)


# College subclasses
# (For simplicity we use the base Student class and set college/department fields directly.)


# === Create sample students ===
student1 = Student("Kayiwa John", "2020/U/172", "2020172")
student2 = Student("Lumu Musa", "2020/U/18283/EVE", "202018283")
student2.college = "CoCIS"
student2.department = "Networks"

student3 = Student("Adongo Diana", "2020/U/1725", "20201725")
student3.college = "CoCIS"
student3.department = "Computer Science"

# === Print statements ===
student1.print_statement()
student2.print_statement()
student3.print_statement()