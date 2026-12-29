def create_plan():

    tasks = [
        "identify_student",
        "retrieve_transcript",
        "retrieve_course",
        "retrieve_policy",
        "check_prerequisites",
        "check_restrictions",
        "check_availability",
        "determine_eligibility",
        "generate_response"
    ]

    return tasks


def forward_planning(student, course):

    print("\nFORWARD PLANNING")

    print("Current student:", student["name"])

    print("Step 1: Retrieve transcript")

    print("Step 2: Retrieve course prerequisites")

    missing = [
        c for c in course["prerequisites"]
        if c not in student["completed_courses"]
    ]

    print("Step 3: Check prerequisite completion")
    print("Missing prerequisites:", missing)

    print("Step 4: Check registration restrictions")
    print("Registration hold:", student["registration_hold"])

    print("Step 5: Check course availability")
    print("Available:", course["available"])

    print("Step 6: Determine eligibility")


def backward_planning(student, course):

    required_conditions = [
        "prerequisites_completed",
        "no_registration_hold",
        "course_available"
    ]

    return required_conditions