from dataclasses import dataclass
from typing import List

PASS_SCORE = 50

@dataclass(frozen=True)
class Student:
    name: str
    grades: List[int]

    def average(self) -> float:
        return sum(self.grades) / len(self.grades) if self.grades else 0.0


class StudentRepository:
    def __init__(self):
        self._students: List[Student] = []

    def add(self, student: Student) -> None:
        self._students.append(student)

    def list_all(self) -> List[Student]:
        return list(self._students)


class StudentService:
    def __init__(self, repo: StudentRepository):
        self.repo = repo

    def add_student(self, name: str, grades: List[int]) -> None:
        self.repo.add(Student(name=name, grades=grades))

    def build_report_lines(self) -> List[str]:
        lines = []
        for st in self.repo.list_all():
            avg = st.average()
            status = "PASS" if avg >= PASS_SCORE else "FAIL"
            lines.append(f"{st.name}: avg={avg:.2f} -> {status}")
        return lines


class ConsoleUI:
    def show(self, lines: List[str]) -> None:
        for line in lines:
            print(line)


def main():
    repo = StudentRepository()
    service = StudentService(repo)
    ui = ConsoleUI()

    service.add_student("Ivan", [60, 70, 40])
    service.add_student("Alice", [90, 80])

    ui.show(service.build_report_lines())


if __name__ == "__main__":
    main()
