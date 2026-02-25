# gradebook.py
# Standard-library-only Gradebook for primary school teacher
# Subjects: Maths, Science, SST, English
# Features: add, delete, view stats, view student, edit, print gradebook, menu, clear, quit

import os
import statistics
from collections import Counter

# Update these if you want (optional)
your_reg_number = '2024/'  # you said you'll update this later
your_name = 'John Doe'     # you said you'll update this later

SUBJECTS = ["Math", "Science", "SST", "English"]

def clear_screen():
    # Cross-platform clear
    os.system('cls' if os.name == 'nt' else 'clear')

def print_menu():
    print("--------------------Menu--------------------")
    print("1 - Add student with marks")
    print("2 - Delete student (given admin_no)")
    print("3 - View statistics about the grades (per subject)")
    print("4 - View student grades (given admin_no)")
    print("5 - Edit student grades (given admin_no)")
    print("6 - Print Gradebook")
    print("m - Print menu")
    print("c - Clear Screen")
    print("q - Quit system\n")

def input_admin_no(prompt="Enter admin number: "):
    # strip whitespace to keep admin_no consistent
    return input(prompt).strip()

def input_name(prompt="Enter student name: "):
    return input(prompt).strip()

def input_mark(subject):
    while True:
        s = input(f"  {subject} mark (0-100) [press Enter to leave blank]: ").strip()
        if s == "":
            return None
        try:
            val = float(s)
        except ValueError:
            print("    Invalid number. Enter 0-100 or leave blank.")
            continue
        if 0 <= val <= 100:
            # store as int if whole number, else keep float
            return int(val) if val.is_integer() else val
        else:
            print("    Mark must be between 0 and 100.")

def print_student(admin_no, student):
    print(f"Admin No: {admin_no}")
    print(f"Name    : {student['name']}")
    for sub in SUBJECTS:
        mark = student.get(sub)
        print(f"{sub:7}: {mark if mark is not None else 'N/A'}")
    print("-" * 30)

de f print_gradebook_table(grade_book):
    # neat tabular display
    headers = ["Admin No", "Name"] + SUBJECTS
    # compute column widths
    rows = []
    for adm, st in grade_book.items():
        row = [adm, st['name']] + [str(st.get(sub, 'N/A')) if st.get(sub) is not None else 'N/A' for sub in SUBJECTS]
        rows.append(row)
    # header widths
    col_widths = [max(len(str(cell)) for cell in col) for col in zip(*(rows + [headers]))] if rows else [len(h) for h in headers]
    # print header
    header_line = " | ".join(h.ljust(w) for h, w in zip(headers, col_widths))
    sep_line = "-+-".join("-" * w for w in col_widths)
    print(header_line)
    print(sep_line)
    for row in rows:
        print(" | ".join(str(cell).ljust(w) for cell, w in zip(row, col_widths)))
    print(f"\nTotal students: {len(rows)}")

def compute_statistics_for_subject(grade_book, subject):
    # collect only non-None marks
    marks = [student[subject] for student in grade_book.values() if student.get(subject) is not None]
    if not marks:
        return None
    # mean (round sensibly), min, max
    mean_val = statistics.mean(marks)
    try:
        # statistics.mode raises if multiple modes; we'll compute with Counter instead
        pass
    except Exception:
        pass
    # compute mode(s) and modal frequency using Counter
    cnt = Counter(marks)
    max_freq = max(cnt.values())
    modes = sorted([m for m, f in cnt.items() if f == max_freq])
    return {
        "mean": round(mean_val, 2),
        "modes": modes,
        "modal_frequency": max_freq,
        "min": min(marks),
        "max": max(marks),
        "count": len(marks)
    }

def show_all_statistics(grade_book):
    if not grade_book:
        print("Gradebook is empty. No statistics to show.")
        return
    for sub in SUBJECTS:
        stats = compute_statistics_for_subject(grade_book, sub)
        print(f"--- {sub} ---")
        if not stats:
            print("  No marks recorded for this subject.")
            continue
        print(f"  Count of marks      : {stats['count']}")
        print(f"  Mean marks          : {stats['mean']}")
        # For modes, display nicely
        if len(stats['modes']) == 1:
            print(f"  Mode mark           : {stats['modes'][0]}")
        else:
            print(f"  Mode marks (multiple): {', '.join(map(str, stats['modes']))}")
        print(f"  Modal frequency     : {stats['modal_frequency']}")
        print(f"  Lowest mark         : {stats['min']}")
        print(f"  Highest mark        : {stats['max']}")
        print()

def add_student_interactive(grade_book):
    admin_no = input_admin_no("Enter admin number for new student: ")
    if admin_no == "":
        print("Admin no cannot be empty.")
        return
    if admin_no in grade_book:
        print(f"Admin no '{admin_no}' already exists. Student not added.")
        return
    name = input_name("Enter student name: ")
    if name == "":
        print("Name cannot be empty.")
        return
    # get marks optionally
    marks = {}
    for sub in SUBJECTS:
        m = input_mark(sub)
        if m is not None:
            marks[sub] = m
    # store
    grade_book[admin_no] = {"name": name}
    for sub in SUBJECTS:
        grade_book[admin_no][sub] = marks.get(sub)
    print("Student added:")
    print_student(admin_no, grade_book[admin_no])
    print(f"Current number of students: {len(grade_book)}")

def delete_student_interactive(grade_book):
    admin_no = input_admin_no("Enter admin_no of student to delete: ")
    if admin_no in grade_book:
        print("The following student will be deleted:")
        print_student(admin_no, grade_book[admin_no])
        confirm = input("Type 'yes' to confirm deletion: ").strip().lower()
        if confirm == 'yes':
            del grade_book[admin_no]
            print("Student deleted.")
        else:
            print("Deletion cancelled.")
    else:
        print(f"No student with admin_no '{admin_no}' found.")

def view_student_interactive(grade_book):
    admin_no = input_admin_no("Enter admin_no of student to view: ")
    student = grade_book.get(admin_no)
    if student:
        print_student(admin_no, student)
    else:
        print(f"No student with admin_no '{admin_no}' found.")

def edit_student_interactive(grade_book):
    admin_no = input_admin_no("Enter admin_no of student to edit: ")
    student = grade_book.get(admin_no)
    if not student:
        print(f"No student with admin_no '{admin_no}' found.")
        return
    print("Current student data:")
    print_student(admin_no, student)
    print("Leave an entry blank to keep existing value.")
    new_name = input_name("New name: ")
    if new_name:
        student['name'] = new_name
    for sub in SUBJECTS:
        m = input_mark(f"{sub} (current: {student.get(sub, 'N/A')})")
        if m is not None:
            student[sub] = m
    print("Student updated:")
    print_student(admin_no, student)

def main():
    grade_book = dict()
    # welcome
    print()
    print("WELCOME TO STUDENTS GRADEBOOK")
    print(f"By {your_name} - {your_reg_number}\n")
    print_menu()

    while True:
        choice = input("\n--------------------\nEnter your choice: ").strip().lower()
        if choice == '1':
            add_student_interactive(grade_book)

        elif choice == '2':
            delete_student_interactive(grade_book)

        elif choice == '3':
            show_all_statistics(grade_book)

        elif choice == '4':
            view_student_interactive(grade_book)

        elif choice == '5':
            edit_student_interactive(grade_book)

        elif choice == '6':
            if grade_book:
                print_gradebook_table(grade_book)
            else:
                print("Gradebook is empty.")

        elif choice == 'm':
            print_menu()

        elif choice == 'c':
            clear_screen()

        elif choice == 'q':
            print("Bye bye")
            break

        else:
            print("Unrecognized option. Press 'm' to show the menu again.")

if __name__ == "__main__":
    main()