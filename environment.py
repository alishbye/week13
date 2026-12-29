import json
from pathlib import Path

BASE_DIR = Path(__file__).parent / "data"


def load_json(filename):
    file_path = BASE_DIR / filename

    with open(file_path, "r", encoding="utf-8") as file:
        return json.load(file)


def get_student_record(student_id):
    students = load_json("students.json")
    return students.get(student_id)


def get_course_record(course_id):
    courses = load_json("courses.json")
    return courses.get(course_id)


def get_registration_policy():
    policies = load_json("policies.json")
    return policies.get("registration_rules", [])


def get_all_courses():
    return load_json("courses.json")


def get_all_students():
    return load_json("students.json")