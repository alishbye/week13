
import json
from pathlib import Path
from mcp.server.fastmcp import FastMCP

mcp = FastMCP("UniversityServices")

BASE = Path(__file__).parent / "data"


# Load JSON data
def load_data(filename):
    file_path = BASE / filename

    with open(file_path, "r", encoding="utf-8") as f:
        return json.load(f)


# 1. Get Student Record
@mcp.tool()
def get_student(student_id: str) -> str:
    """Retrieve student academic record."""

    students = load_data("students.json")

    return json.dumps(
        students.get(student_id, {"error": "Student not found"})
    )


# 2. Get Course Information
@mcp.tool()
def get_course(course_id: str) -> str:
    """Retrieve course information."""

    courses = load_data("courses.json")

    return json.dumps(
        courses.get(course_id, {"error": "Course not found"})
    )


# 3. Check Prerequisites
@mcp.tool()
def check_prerequisites(student_id: str, course_id: str) -> str:
    """Check whether student completed course prerequisites."""

    students = load_data("students.json")
    courses = load_data("courses.json")

    student = students.get(student_id)
    course = courses.get(course_id)

    if not student or not course:
        return json.dumps({
            "error": "Student or course not found"
        })

    completed = student["completed_courses"]
    required = course["prerequisites"]

    missing = [
        c for c in required if c not in completed
    ]

    return json.dumps({
        "passed": len(missing) == 0,
        "missing_courses": missing
    })


# 4. Check Registration Restrictions
@mcp.tool()
def check_restrictions(student_id: str) -> str:
    """Check student registration restrictions."""

    students = load_data("students.json")
    student = students.get(student_id)

    if not student:
        return json.dumps({
            "error": "Student not found"
        })

    return json.dumps({
        "registration_hold": student["registration_hold"],
        "allowed": not student["registration_hold"]
    })


# 5. Check Course Availability
@mcp.tool()
def check_course_availability(course_id: str) -> str:
    """Check whether course is available."""

    courses = load_data("courses.json")
    course = courses.get(course_id)

    if not course:
        return json.dumps({
            "error": "Course not found"
        })

    return json.dumps({
        "course_id": course_id,
        "available": course["available"]
    })


# 6. Get Registration Policy
@mcp.tool()
def get_registration_policy() -> str:
    """Retrieve registration policies as an MCP tool."""

    return json.dumps(
        load_data("policies.json")
    )


# MCP Resource
@mcp.resource("university://policies/registration")
def registration_policy() -> str:
    """Registration policy resource."""

    return json.dumps(
        load_data("policies.json")
    )


# MCP Prompt
@mcp.prompt()
def analyze_registration(student_id: str, course_id: str) -> str:
    """Analyze student registration eligibility."""

    return (
        f"Analyze registration eligibility for student {student_id} "
        f"and course {course_id}. Check academic record, prerequisites, "
        "registration restrictions, course availability and university "
        "policies. Explain the final decision and any alternatives."
    )


if __name__ == "__main__":
    mcp.run(transport="stdio")
