#YIGA JOSEPH MARY
def calculate_gpa(marks):
    """
    Converts marks to grade points
    70-100: 5, 60-69: 4, 50-59: 3, 40-49: 2, 0-39: 0
    """
    if marks >= 70:
        return 5
    elif marks >= 60:
        return 4
    elif marks >= 50:
        return 3
    elif marks >= 40:
        return 2
    else:
        return 0

def main():
    num_courses = int(input("Enter number of courses: "))
    total_points = 0
    total_courses = num_courses

    for i in range(num_courses):
        marks = float(input(f"Enter marks for course {i+1}: "))
        grade_point = calculate_gpa(marks)
        print(f"Grade Point for course {i+1}: {grade_point}")
        total_points += grade_point

    cgpa = total_points / total_courses
    print(f"\nYour CGPA is: {cgpa:.2f}")

if __name__ == "__main__":
    main()
