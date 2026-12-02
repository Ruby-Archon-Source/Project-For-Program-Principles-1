"""Course and grade management menu."""


def get_number(prompt, minimum=None, maximum=None, allow_decimal=True):
    while True:
        try:
            value = float(input(prompt)) if allow_decimal else int(input(prompt))
            if minimum is not None and value < minimum:
                print(f"Value must be at least {minimum}.")
            elif maximum is not None and value > maximum:
                print(f"Value must be no more than {maximum}.")
            else:
                return value
        except ValueError:
            print("Invalid input. Please enter a numeric value.")


def add_course(profile):
    name = input("Course name: ").strip()
    if not name:
        print("Course name cannot be blank.")
        return
    credits = get_number("Credit hours: ", 1, 10, allow_decimal=False)
    if profile.add_course(name, credits):
        print(f"{name} added.")
    else:
        print("That course already exists.")


def add_grade(profile):
    if not profile.courses:
        print("Add a course first.")
        return
    names = list(profile.courses.keys())
    for index, name in enumerate(names, 1):
        print(f"{index}. {name}")
    selection = get_number("Select course number: ", 1, len(names), False)
    course = names[int(selection) - 1]
    label = input("Grade item label: ").strip() or "Grade item"
    score = get_number("Score (0-100): ", 0, 100)
    weight = get_number("Weight (for example, 20): ", 0.01, 100)
    profile.add_grade_item(course, label, score, weight)
    print("Grade item added.")


def show_course_averages(profile):
    if not profile.courses:
        print("No courses have been added.")
        return
    for course in profile.courses:
        average = profile.compute_course_average(course)
        letter = profile.letter_grade(average)
        if average is None:
            print(f"{course} - Current Average: Not Available")
        else:
            print(f"{course} - Current Average: {average:.1f} ({letter})")
    overall = profile.compute_overall_gpa()
    if overall is None:
        print("Overall average: Not Available")
    else:
        print(f"Overall credit-weighted average: {overall:.2f}")


def course_manager_menu(profile):
    while True:
        print("\nCourse & Grade Manager")
        print("1. Add course")
        print("2. Add graded item")
        print("3. Show course averages and overall average")
        print("4. Return to main menu")
        choice = input("Choose an option: ").strip()
        if choice == "1":
            add_course(profile)
        elif choice == "2":
            add_grade(profile)
        elif choice == "3":
            show_course_averages(profile)
        elif choice == "4":
            break
        else:
            print("Invalid selection.")
