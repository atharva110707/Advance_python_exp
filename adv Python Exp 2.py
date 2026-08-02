# =====================================================
# Experiment No. 2
# Course : Advanced Python
# Title  : Dynamic Report Generator using Decorators,
#          Class Methods and Magic Methods
# Author : Atharva Shingate
# =====================================================

# Decorator Function
def report_decorator(func):
    def wrapper(*args, **kwargs):
        print("\n********************************")
        print("      Student Progress Report")
        print("********************************")

        func(*args, **kwargs)

        print("********************************")
        print("        Report Completed")
        print("********************************")

    return wrapper


class StudentReport:

    total_students = 0

    def __init__(self, name, course, percentage):
        self.name = name
        self.course = course
        self.percentage = percentage
        StudentReport.total_students += 1

    # Magic Method
    def __str__(self):
        return (f"Student Name : {self.name}\n"
                f"Course       : {self.course}\n"
                f"Percentage   : {self.percentage}%")

    # Decorator
    @report_decorator
    def show_report(self):
        print(self)
        print("Grade :", self.get_grade(self.percentage))

    # Static Method
    @staticmethod
    def get_grade(percentage):
        if percentage >= 85:
            return "A"
        elif percentage >= 70:
            return "B"
        elif percentage >= 50:
            return "C"
        else:
            return "Fail"

    # Class Method
    @classmethod
    def show_total_reports(cls):
        print("\nTotal Reports Generated :", cls.total_students)


name = input("Enter Student Name : ")
course = input("Enter Course Name : ")
percentage = float(input("Enter Percentage : "))

student = StudentReport(name, course, percentage)

student.show_report()

StudentReport.show_total_reports()