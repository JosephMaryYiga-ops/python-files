import os  # used only to clear the screen
# -----------------------------------------
# Welcome message and menu
# -----------------------------------------
print("\nWELCOME TO STUDENTS GRADEBOOK SYSTEM")
print("Developed by:")
print("1. JOSEPH MARY YIGA - 25/U/03615/EVE")
print("2. KWIZERA SAMUEL - 25/X/03426/PS")
print("3. NYERERE SHANTINAH - 25/U/O3549/EVE")
print("4. MUBIRU ELIJAH - 25/U/30801/PSA")
print("5. BAGONZA JULIUS - 25/U/03352/EVE")
print()


def print_menu():
    print("-------------------- MENU --------------------")
    print("1 - Add student with marks")
    print("2 - Delete student, given an admin_no")
    print("3 - View statistics about the grades")
    print("4 - View student grades (given admin_no)")
    print("5 - Edit student grades")
    print("6 - Print Gradebook")
    print("m - Display menu")
    print("c - Clear screen")
    print("q - Quit system")
    print("----------------------------------------------")
print_menu()    

# -----------------------------------------
# Helper Functions
# -----------------------------------------

def calculate_statistics(subject_marks):
    """Given a list of marks, compute mean, mode, lowest, highest, and frequency of mode."""
    if not subject_marks:
        return None, None, None, None, None

    # Mean (average)
    mean_mark = sum(subject_marks) / len(subject_marks)

    # Mode and frequency (manual calculation)
    mode_mark = subject_marks[0] #the highest no.
    max_count = 0  #no. of marksq
    for mark in subject_marks:
        count = subject_marks.count(mark)
        if count > max_count:
            max_count = count
            mode_mark = mark

    # Lowest and Highest marks
    lowest = min(subject_marks)
    highest = max(subject_marks)

    return mean_mark, mode_mark, max_count, lowest, highest




# -----------------------------------------
# Initialize gradebook dictionary
# -----------------------------------------
grade_book = {}  # key: admin_no, value: dict of name and subject marks

# -----------------------------------------
# Main Program Loop
# -----------------------------------------
while True:
    choice = input("\nEnter your choice: ").strip()

    # 1️⃣ ADD STUDENT
    if choice == '1':
        admin_no = input("Enter Admin Number: ").strip()

        # Ensure admin_no is unique
        if admin_no in grade_book:
            print("Admin number already exists! Try another.")
            continue

        name = input("Enter student name: ").strip()

        # Input marks and validate
        try:
            science = float(input("Enter Science marks (0-100): "))
            sst = float(input("Enter SST marks (0-100): "))
            eng = float(input("Enter English marks (0-100): "))
            math = float(input("Enter Maths marks (0-100): "))
        except:
            print("Invalid marks! Please enter numbers only.")
            continue

        # Validate range
        for mark in [science, sst, eng, math]:
            if mark < 0 or mark > 100:
                print("Marks must be between 0 and 100.")
                break
        else:
            # Only save if all marks are valid
            grade_book[admin_no] = {
                "name": name,
                "Science": science,
                "SST": sst,
                "English": eng,
                "Math": math
            }
            print(f"Student '{name}' added successfully!")
            print(f"Total students: {len(grade_book)}")

    # 2️⃣ DELETE STUDENT
    elif choice == '2':
        admin_no = input("Enter Admin Number to delete: ").strip()
        if admin_no in grade_book:
            del grade_book[admin_no]
            print("Student deleted successfully.")
        else:
            print("Student not found!")

    # 3️⃣ VIEW STATISTICS
    elif choice == '3':
        if not grade_book:
            print("No students in the gradebook yet.")
            continue

        subjects = ["Science", "SST", "English", "Math"]
        for subject in subjects:
            marks = [info[subject] for info in grade_book.values()]
            mean_val, mode_val, freq, lowest, highest = calculate_statistics(marks)

            print(f"\nStatistics for {subject}:")
            print(f"Mean marks: {mean_val:.2f}")
            print(f"Mode mark: {mode_val}")
            print(f"Modal frequency: {freq}")
            print(f"Lowest mark: {lowest}")
            print(f"Highest mark: {highest}")

    # 4️⃣ VIEW STUDENT GRADES (by admin_no)
    elif choice == '4':
        admin_no = input("Enter Admin Number: ").strip()
        if admin_no not in grade_book:
            print("Student not found!")
            continue
        info = grade_book[admin_no]
        print("\nStudent Details:")
        print(f"Admin No: {admin_no}")
        print(f"Name: {info['name']}")
        print(f"Science: {info['Science']}")
        print(f"SST: {info['SST']}")
        print(f"English: {info['English']}")
        print(f"Math: {info['Math']}")

    # 5️⃣ EDIT STUDENT GRADES
    elif choice == '5':
        admin_no = input("Enter Admin Number to edit: ").strip()
        if admin_no not in grade_book:    
            print("Student not found!")
            continue

        print(f"Editing grades for {grade_book[admin_no]['name']}")
        try:
            grade_book[admin_no]["Science"] = float(input("Enter new Science marks: "))
            grade_book[admin_no]["SST"] = float(input("Enter new SST marks: "))
            grade_book[admin_no]["English"] = float(input("Enter new English marks: "))
            grade_book[admin_no]["Math"] = float(input("Enter new Maths marks: "))
            print("Grades updated successfully!")
        except:
            print("Invalid input. Grades not updated.")

    # 6️⃣ PRINT GRADEBOOK
    elif choice == '6':
        if not grade_book:
            print("Gradebook is empty.")
            continue

        print("\n---------------- GRADEBOOK ----------------")
        print("Admin No\tName\tScience\tSST\tEng\tMath")
        print("--------------------------------------------------")

        for admin_no, info in grade_book.items():
            print(f"{admin_no}\t{info['name']}\t{info['Science']}\t{info['SST']}\t{info['English']}\t{info['Math']}")

    # 7️⃣ DISPLAY MENU
    elif choice == 'm':
        print_menu()

    # 8️⃣ CLEAR SCREEN
    elif choice == 'c':
        os.system('cls' if os.name == 'nt' else 'clear')
        print_menu()

    # 9️⃣ QUIT SYSTEM
    elif choice == 'q':
        print("Exiting system... Goodbye!")
        break

    # ❌ INVALID CHOICE
    else:
        print("Invalid choice! Enter 'm' to see the menu again.")
