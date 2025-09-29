from dataclasses import dataclass

from SchoolApp.student_model import Student


@dataclass
class Teacher:
    name: str
    subject: str
    background: str

    def record_grade(self, student: Student, score: float):
        """Teacher assigns a grade to their subject for the student."""
        student.assign_grade(self.subject, score)


if __name__ == '__main__':
    t_math = Teacher(name="Mr. Rao", subject="Math", background="M.Sc. Math, 10 yrs exp")
    print(t_math.name)