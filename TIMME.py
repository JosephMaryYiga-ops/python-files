password = "admin"
while True:
    now = input("enter your password:")
    if now == password:
      new = input("enter new password")
      break
    else:
      print("invalid password")
class Students:
    def __init__(self,student_no , name, date_of_birth, course,reg_no,borrowed_books):
        self.student_no = student_no
        self.name = name
        self.date_of_birth = date_of_birth
        self.course = course
        self.reg_no = reg_no
        self.borrowed_books = borrowed_books

class Books:
    def __init__(self,ISBN_no, author, year, title, serial_no, no_of_copies):
        self.ISBN_no = ISBN_no
        self.author = author
        self.year = year
        self.title = title
        self.serial_no = serial_no
        self.no_of_copies = no_of_copies

def print_menu():
    print("--------------MENU-------------------")
    print("1. Add a student")
    print("2. Add a book")
    print("3. Rent a book")
    print("4. Print a list of students with books")
    print("5. student details")
    print("6. Details of the book")
    print("7. quit program")
    print("---------------------------------------")


print(print_menu())
#add student
while True:
    choice = input("\nEnter your choice: ").strip()
    if choice == '1':
       admin_no = input("Enter Admin Number: ").strip()






