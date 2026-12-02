"""Seven-day study planner and recursive weekly-hours total."""

DAYS = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]


def collect_study_hours():
    hours = {}
    for day in DAYS:
        while True:
            try:
                value = float(input(f"Total study hours for {day}: "))
                if value < 0:
                    print("Hours cannot be negative.")
                else:
                    hours[day] = value
                    break
            except ValueError:
                print("Invalid input. Enter a number.")
    return hours


def build_study_plan(daily_hours, difficulties):
    """Allocate each day's hours in proportion to each course's difficulty."""
    plan = {}
    total_difficulty = sum(difficulties.values())
    for day in DAYS:
        available = daily_hours.get(day, 0)
        plan[day] = {}
        if available > 0 and total_difficulty > 0:
            for course, difficulty in difficulties.items():
                plan[day][course] = round(available * difficulty / total_difficulty, 2)
    return plan


def display_study_plan(plan):
    print("\nYour Weekly Study Plan")
    weekly_total = 0
    for day, assignments in plan.items():
        print(f"\n{day}:")
        if not assignments:
            print("  No study scheduled.")
        else:
            for course, hours in assignments.items():
                print(f"  {course} - {hours:g} hours")
                weekly_total += hours
    print(f"\nApproximate allocated hours: {weekly_total:g}")


def recursive_sum(hours_list):
    """Return the sum of a list using recursion."""
    if not hours_list:
        return 0
    return hours_list[0] + recursive_sum(hours_list[1:])
