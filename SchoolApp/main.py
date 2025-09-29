# main.py
from SchoolApp.student_model import Student
from SchoolApp.teachers_models import Teacher



def main():
    # Create students
    s1 = Student(name="Sairam", grade_level=10)
    s2 = Student(name="Venkat", grade_level=10)

    # Create teachers
    t_math = Teacher(name="Mr. Rao", subject="Math", background="M.Sc. Math, 10 yrs exp")
    t_science = Teacher(name="Ms. Priya", subject="Science", background="M.Sc. Physics, 7 yrs exp")

    # Teachers give grades
    t_math.record_grade(s1, 95)
    t_science.record_grade(s1, 88)

    t_math.record_grade(s2, 75)
    t_science.record_grade(s2, 92)

    # Show results
    print(f"\n{s1.name} (Grade {s1.grade_level})")
    print("Grades:", s1.grades)
    print("Average:", s1.calculate_average())

    print(f"\n{s2.name} (Grade {s2.grade_level})")
    print("Grades:", s2.grades)
    print("Average:", s2.calculate_average())


if __name__ == "__main__":
    main()
