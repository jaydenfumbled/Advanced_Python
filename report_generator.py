"""
Assignment 02: Dynamic Report Generator (OOP)

Uses:
    - a decorator      -> adds a border of stars around the printed report
    - a class method   -> changes the template shared by every report
    - a magic method   -> __str__ decides how a report object is printed
"""


# Decorator
def decorate_report(func):
    def wrapper(*args):
        print("*" * 40)
        func(*args)
        print("*" * 40)
    return wrapper


class Report:

    template = "Default Template"     # class attribute shared by all reports

    # Constructor
    def __init__(self, title, content):
        self.title = title
        self.content = content

    # Class Method
    @classmethod
    def change_template(cls, new_template):
        cls.template = new_template

    # Magic Method
    def __str__(self):
        return (f"Template: {self.template}\n"
                f"Title: {self.title}\n"
                f"Content: {self.content}")

    # Decorated Method
    @decorate_report
    def show_report(self):
        print(self)


# Main Program
if __name__ == "__main__":
    r1 = Report("Python Project", "Dynamic Report Generator using OOP")
    print("Before changing the template:")
    r1.show_report()

    Report.change_template("Student Report")

    r2 = Report("Monthly Attendance", "All students attended 92% of classes")
    print("\nAfter changing the template (applies to every report):")
    r1.show_report()
    r2.show_report()
