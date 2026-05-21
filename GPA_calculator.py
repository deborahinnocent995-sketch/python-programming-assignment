# Student Grade System (GPA Calculator)

def get_grade_and_points(score):
    """Convert a score into a grade and grade point."""
    if 70 <= score <= 100:
        return "A", 5
    elif 60 <= score <= 69:
        return "B", 4
    elif 50 <= score <= 59:
        return "C", 3
    elif 45 <= score <= 49:
        return "D", 2
    elif 40 <= score <= 44:
        return "E", 1
    elif 0 <= score <= 39:
        return "F", 0
    else:
        return None, None

def calculate_gpa(courses):
    """Calculate GPA using the formula: sum(grade_point * credit_unit) / sum(credit_unit)."""
    total_grade_points = sum(c["grade_point"] * c["credit_unit"] for c in courses)
    total_credit_units = sum(c["credit_unit"] for c in courses)

    if total_credit_units == 0:
        return 0

    gpa = total_grade_points / total_credit_units
    return round(gpa, 2)

def main():
    """Main function to run the GPA calculator."""
    print("=" * 40)
    print("   Student Grade System (GPA Calculator)")
    print("=" * 40)

    courses = []

    while True:
        print("\nEnter course details (or type 'done' to finish):")
        course_name = input("Course name: ").strip()

        if course_name.lower() == "done":
            if len(courses) == 0:
                print("No courses entered. Exiting.")
                return
            break

        # Get and validate score
        try:
            score = float(input("Score (0-100): "))
            if not (0 <= score <= 100):
                print("Score must be between 0 and 100.")
                continue
        except ValueError:
            print("Invalid score. Please enter a number.")
            continue

        # Get and validate credit unit
        try:
            credit_unit = int(input("Credit unit: "))
            if credit_unit <= 0:
                print("Credit unit must be a positive number.")
                continue
        except ValueError:
            print("Invalid credit unit. Please enter a whole number.")
            continue

        grade, grade_point = get_grade_and_points(score)
        print(f"Grade: {grade}")

        courses.append({
            "name": course_name,
            "score": score,
            "credit_unit": credit_unit,
            "grade": grade,
            "grade_point": grade_point
        })

    # Display summary
    print("\n" + "=" * 40)
    print("         Grade Summary")
    print("=" * 40)
    print(f"{'Course':<12} {'Score':<8} {'Credit':<8} {'Grade':<6} {'GP'}")
    print("-" * 40)
    for c in courses:
        print(f"{c['name']:<12} {c['score']:<8} {c['credit_unit']:<8} {c['grade']:<6} {c['grade_point']}")

    gpa = calculate_gpa(courses)
    total_credits = sum(c["credit_unit"] for c in courses)
    print("-" * 40)
    print(f"Total Credit Units: {total_credits}")
    print(f"Final GPA = {gpa}")

main()
