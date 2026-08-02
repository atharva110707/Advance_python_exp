# =====================================================
# Experiment No. 2
# Course : Advanced Python
# Title  : Dynamic Report Generator
# Author : Atharva Shingate
# =====================================================

def report_decorator(func):
    def wrapper(*args, **kwargs):
        print("\n========== REPORT ==========")
        func(*args, **kwargs)
        print("============================")
    return wrapper


class Report:

    report_count = 0

    def __init__(self, student_name, subject, marks):
        self.student_name = student_name
        self.subject = subject
        self.marks = marks
        Report.report_count += 1

    @report_decorator
    def display(self):
        print(self)

    def __str__(self):
        return f"Name    : {self.student_name}\nSubject : {self.subject}\nMarks   : {self.marks}"

    @classmethod
    def total_reports(cls):
        print("Total Reports Generated :", cls.report_count)

    @staticmethod
    def calculate_grade(marks):
        if marks >= 90:
            return "A+"
        elif marks >= 75:
            return "A"
        elif marks >= 60:
            return "B"
        elif marks >= 40:
            return "C"
        else:
            return "Fail"


name = input("Enter Student Name : ")
subject = input("Enter Subject : ")
marks = int(input("Enter Marks : "))

r1 = Report(name, subject, marks)

r1.display()

print("Grade :", Report.calculate_grade(marks))

Report.total_reports()