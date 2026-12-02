"""StudentProfile class and course/grade calculations."""


class StudentProfile:
    def __init__(self, name, major):
        self.name = name
        self.major = major
        # Each course maps to credits and a list of grade items.
        self.courses = {}

    def add_course(self, course_name, credit_hours):
        if course_name not in self.courses:
            self.courses[course_name] = {"credits": credit_hours, "items": []}
            return True
        return False

    def add_grade_item(self, course, label, score, weight):
        if course not in self.courses:
            return False
        self.courses[course]["items"].append(
            {"label": label, "score": score, "weight": weight}
        )
        return True

    def compute_course_average(self, course):
        if course not in self.courses:
            return None
        items = self.courses[course]["items"]
        if not items:
            return None
        total_weight = sum(item["weight"] for item in items)
        if total_weight <= 0:
            return None
        return sum(item["score"] * item["weight"] for item in items) / total_weight

    def letter_grade(self, average):
        if average is None:
            return "N/A"
        if average >= 90:
            return "A"
        elif average >= 80:
            return "B"
        elif average >= 70:
            return "C"
        elif average >= 60:
            return "D"
        else:
            return "F"

    def compute_overall_gpa(self):
        weighted_total = 0
        credit_total = 0
        for course, details in self.courses.items():
            average = self.compute_course_average(course)
            if average is not None:
                weighted_total += average * details["credits"]
                credit_total += details["credits"]
        if credit_total == 0:
            return None
        return weighted_total / credit_total

    def __str__(self):
        lines = [f"Student: {self.name}", f"Major: {self.major}", "Courses:"]
        if not self.courses:
            lines.append("- No courses added")
        else:
            for course, details in self.courses.items():
                average = self.compute_course_average(course)
                if average is None:
                    result = "Not Available"
                else:
                    result = f"{average:.1f} ({self.letter_grade(average)})"
                lines.append(f"- {course} ({details['credits']} credits): {result}")
        overall = self.compute_overall_gpa()
        lines.append(
            "Overall Average: Not Available" if overall is None
            else f"Overall Average (credit-weighted): {overall:.2f}"
        )
        return "\n".join(lines)
