
def replan(student, course, all_courses):

    if course["available"]:
        return []

    print("\nOriginal plan is invalid.")
    print("Replanning...")

    alternatives = []

    completed = set(student.get("completed_courses", []))
    failed = set(student.get("failed_courses", []))

    for course_id, alternative in all_courses.items():

        # Ignore the original unavailable course
        if course_id == course.get("course_id"):
            continue

        # Skip completed and failed courses
        if course_id in completed or course_id in failed:
            continue

        # Skip unavailable courses
        if not alternative.get("available", False):
            continue

        # Check prerequisites
        prerequisites = alternative.get("prerequisites", [])

        if all(prerequisite in completed for prerequisite in prerequisites):
            alternatives.append(course_id)

    print("Alternative courses:", alternatives)

    if alternatives:
        print("Alternative registration options found.")
    else:
        print("No suitable alternative courses available.")

    return alternatives
