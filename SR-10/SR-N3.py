import csv
from collections import defaultdict


def calculate_average_grades(filename="SR-N3.csv"):
    student_grades = defaultdict(list)

    try:
        with open(filename, mode="r", encoding="utf-8") as file:
            reader = csv.DictReader(file)
            for row in reader:
                name = row["ФИО"].strip()
                grade = float(row["Оценка"])
                student_grades[name].append(grade)
    except FileNotFoundError:
        print(f"Файл {filename} не найден.")
        return

    print("Средний балл студентов:")
    for student, grades in student_grades.items():
        avg = sum(grades) / len(grades)
        print(f"{student}: {avg:.2f}")


if __name__ == "__main__":
    calculate_average_grades()
