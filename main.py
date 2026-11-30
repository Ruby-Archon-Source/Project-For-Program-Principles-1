"""Buff Brain: student course, study, and campus management application."""
import os
from student_profile import StudentProfile
from planner import collect_study_hours, build_study_plan, display_study_plan, recursive_sum
from directory import load_directory, directory_menu
from course_manager import course_manager_menu

DATA_FILE = "campus_data.txt"
PROFILE_FILE = "student_profile.txt"


def get_nonempty(prompt):
    while True:
        value = input(prompt).strip()
        if value:
            return value
        print("Please enter a value.")


def load_saved_profile():
    """Load a previously saved name/major, or prompt for a new profile."""
    if os.path.exists(PROFILE_FILE):
        try:
            with open(PROFILE_FILE, "r", encoding="utf-8") as file:
                lines = [line.strip() for line in file.readlines()]
            if len(lines) >= 2 and lines[0] and lines[1]:
                return StudentProfile(lines[0], lines[1])
        except OSError:
            pass
    name = get_nonempty("Enter student name: ")
    major = get_nonempty("Enter major: ")
    return StudentProfile(name, major)


def save_profile(profile):
    try:
        with open(PROFILE_FILE, "w", encoding="utf-8") as file:
            file.write(profile.name + "\n")
            file.write(profile.major + "\n")
        print("Student profile saved.")
    except OSError as error:
        print(f"Could not save profile: {error}")


def study_planner_menu(profile):
    if not profile.courses:
        print("Add courses in Course & Grade Manager before creating a study plan.")
        return
    difficulties = {}
    for course in profile.courses:
        while True:
            try:
                rating = int(input(f"Difficulty for {course} (1-5): "))
                if 1 <= rating <= 5:
                    difficulties[course] = rating
                    break
                print("Enter a difficulty from 1 to 5.")
            except ValueError:
                print("Invalid input. Enter a whole number.")
    daily_hours = collect_study_hours()
    plan = build_study_plan(daily_hours, difficulties)
    display_study_plan(plan)
    totals = [sum(day_plan.values()) for day_plan in plan.values()]
    print(f"Weekly study hours: {recursive_sum(totals):g}")


def show_menu():
    print("\nWelcome to Buff Brain")
    print("1. Course & Grade Manager")
    print("2. Study Planner")
    print("3. Campus Directory")
    print("4. Show Student Profile")
    print("5. Exit")


def main():
    profile = load_saved_profile()
    directory = load_directory(DATA_FILE)
    while True:
        show_menu()
        choice = input("Choose an option (1-5): ").strip()
        if choice == "1":
            course_manager_menu(profile)
        elif choice == "2":
            study_planner_menu(profile)
        elif choice == "3":
            directory_menu(directory)
        elif choice == "4":
            print(profile)
        elif choice == "5":
            save_profile(profile)
            print("Goodbye! Good luck with your studies.")
            break
        else:
            print("Invalid selection. Please choose 1 through 5.")


if __name__ == "__main__":
    import os
    main()
