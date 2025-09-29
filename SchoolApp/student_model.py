from dataclasses import dataclass, field

@dataclass
class Student:
    name: str
    grade_level: int
    grades: dict = field(default_factory=dict)

    def assign_grade(self, course: str, score: float):
        """Add or update a grade for a course."""
        self.grades[course] = score

    def calculate_average(self) -> float:
        """Return average score across all courses."""
        if not self.grades:
            return 0.0
        return sum(self.grades.values()) / len(self.grades)


if __name__ == '__main__':
    s1 = Student(name="Sairam", grade_level=10)
    print(s1.name)