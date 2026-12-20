import sqlite3
from datetime import datetime
from random import randint

import faker

NUMBER_STUDENTS = 40
NUMBER_GROUPS = 3
NUMBER_SUBJECTS = 8
NUMBER_TEACHERS = 5
NUMBER_GRADES = 15

SUBJECT_NAMES = ["Математика", "Фізика", "Хімія", "Біологія",
                 "Історія", "Інформатика", "Англійська", "Географія"]


def generate_fake_data(number_students, number_teachers):
    fake_data = faker.Faker()

    fake_students = [fake_data.name() for _ in range(number_students)]
    fake_teachers = [fake_data.name() for _ in range(number_teachers)]

    return fake_students, fake_teachers


def prepare_data(students, teachers):
    # 1. Групи: кортежі з однією назвою
    for_groups = []
    for i in range(1, NUMBER_GROUPS + 1):
        for_groups.append((f"Група {i}",))

    # 2. Викладачі: кожне ім'я стає кортежем
    for_teachers = []
    for teacher in teachers:
        for_teachers.append((teacher,))

    # 3. Студенти: ім'я + випадкова група
    for_students = []
    for student in students:
        for_students.append((student, randint(1, NUMBER_GROUPS)))

    # 4. Предмети: назва + випадковий викладач
    for_subjects = []
    for subject in SUBJECT_NAMES[:NUMBER_SUBJECTS]:
        for_subjects.append((subject, randint(1, NUMBER_TEACHERS)))

    # 5. Оцінки: для кожного студента NUMBER_GRADES оцінок
    for_grades = []
    for student_id in range(1, NUMBER_STUDENTS + 1):
        for _ in range(NUMBER_GRADES):
            grade_date = datetime(2026, randint(1, 12), randint(1, 28)).date()
            for_grades.append((
                student_id,
                randint(1, NUMBER_SUBJECTS),
                randint(1, 5),
                grade_date.isoformat(),
            ))

    return for_groups, for_teachers, for_students, for_subjects, for_grades


def insert_data_to_db(groups, teachers, students, subjects, grades):
    with sqlite3.connect("university.db") as con:
        cur = con.cursor()
        cur.execute("PRAGMA foreign_keys = ON;")

        cur.executemany("INSERT INTO groups (name) VALUES (?)", groups)
        cur.executemany("INSERT INTO teachers (fullname) VALUES (?)", teachers)
        cur.executemany("INSERT INTO students (fullname, group_id) VALUES (?, ?)", students)
        cur.executemany("INSERT INTO subjects (name, teacher_id) VALUES (?, ?)", subjects)
        cur.executemany(
            "INSERT INTO grades (student_id, subject_id, grade, date_received) VALUES (?, ?, ?, ?)",
            grades,
        )

        con.commit()


if __name__ == "__main__":
    students, teachers = generate_fake_data(NUMBER_STUDENTS, NUMBER_TEACHERS)
    insert_data_to_db(*prepare_data(students, teachers))