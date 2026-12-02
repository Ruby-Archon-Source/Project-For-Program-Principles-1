"""Campus directory loaded from campus_data.txt."""


def load_directory(filename):
    people = []
    try:
        with open(filename, "r", encoding="utf-8") as file:
            for line in file:
                parts = [part.strip() for part in line.strip().split(",")]
                if len(parts) == 4:
                    people.append({
                        "name": parts[0], "role": parts[1],
                        "department": parts[2], "building": parts[3]
                    })
    except FileNotFoundError:
        print(f"Directory data file '{filename}' was not found.")
    except OSError as error:
        print(f"Could not read directory file: {error}")
    return people


def print_person(person):
    print(f"Name: {person['name']}")
    print(f"Role: {person['role']}")
    print(f"Department: {person['department']}")
    print(f"Building: {person['building']}")
    print("-" * 25)


def search_by_name(people, name):
    matches = [person for person in people if person["name"].lower() == name.lower()]
    if matches:
        for person in matches:
            print_person(person)
    else:
        print(f"No results found for '{name}'.")


def list_by_field(people, field, value):
    matches = [person for person in people if person[field].lower() == value.lower()]
    if matches:
        for person in matches:
            print_person(person)
    else:
        print(f"No results found for '{value}'.")


def directory_menu(people):
    while True:
        print("\nCampus Directory")
        print("1. Search by name")
        print("2. List by department")
        print("3. List by building")
        print("4. Return to main menu")
        choice = input("Choose an option: ").strip()
        if choice == "1":
            search_by_name(people, input("Enter full name: ").strip())
        elif choice == "2":
            list_by_field(people, "department", input("Enter department: ").strip())
        elif choice == "3":
            list_by_field(people, "building", input("Enter building: ").strip())
        elif choice == "4":
            break
        else:
            print("Invalid selection.")
