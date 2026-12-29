from environment import (
    get_student_record,
    get_course_record,
    get_registration_policy,
    get_all_courses
)

from planner import (
    create_plan,
    forward_planning,
    backward_planning
)

from dependency_graph import run_dag

from replanner import replan


def registration_agent(student_id, course_id):

    print("\n================================")
    print("STUDENT FACILITATION AGENT")
    print("================================")

    # 1. Identify student

    student = get_student_record(student_id)

    if not student:
        return "Student record not found."

    # 2. Retrieve course

    course = get_course_record(course_id)

    if not course:
        return "Course not found."

    # 3. Retrieve policies

    policies = get_registration_policy()

    print("\nRegistration Policies:")

    for policy in policies:
        print("-", policy)

    # 4. Execute planning tasks

    print("\n========== PLANNING WORKFLOW ==========")

    for task in create_plan():
        print("Executing:", task)

    # 5. Execute DAG

    run_dag()

    # 6. Forward planning

    forward_planning(student, course)

    # 7. Backward planning

    print("\nBackward Planning:")
    print(backward_planning(student, course))

    # 8. Check prerequisites

    missing = [
        c for c in course["prerequisites"]
        if c not in student["completed_courses"]
    ]

    if missing:
        return f"Not eligible. Missing prerequisites: {missing}"

    # 9. Check registration restrictions

    if student["registration_hold"]:
        return "Registration blocked due to an administrative hold."

    # 10. Check availability and replan

    if not course["available"]:

        alternatives = replan(
            student,
            course,
            get_all_courses()
        )

        return (
            f"Course {course_id} is unavailable. "
            f"Alternative courses: {alternatives}"
        )

    # 11. Final decision

    return (
        f"Student {student_id} is eligible "
        f"for registration in {course_id}."
    )


if __name__ == "__main__":

    test_cases = [
        ("S101", "CS401"),
        ("S102", "CS401"),
        ("S103", "CS401"),
        ("S101", "CS402")
    ]

    for student_id, course_id in test_cases:

        print("\n\n********************************")

        print(
            f"Testing: {student_id} -> {course_id}"
        )

        result = registration_agent(
            student_id,
            course_id
        )

        print("\nFINAL RESULT:")
        print(result)