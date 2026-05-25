'''Create a class Student that:
•	Keeps track of the total number of students created.
•	Determines whether a student passed or failed based on a shared passing mark.
•	Provides a method to curve marks by increasing everyone’s marks by a percentage.
•	Has a utility to convert marks (0–100) into letter grades (A, B, C, etc.).
Demonstrate:
1.	Creating multiple students.
2.	Applying a grading curve.
3.	Displaying updated results with letter grades.'''


class student:
    total_students=0
    total_marks=100
    passing_marks=40
    def __init__(self,name,marks):
        self.name=name
        self.marks=marks
    def result(self):
        if self.marks>student.passing_marks:
            return f"{self.name} : passed \nMarks : {self.marks}"
        return f"{self.name} : Failed \nMarks : {self.marks}"
    @classmethod
    def curve_marks(cls,new_marks):
        cls.passing_marks=new_marks
    @staticmethod
    def update_marks(marks):
        if marks>=90:
            print("grade A")
        elif marks>=75:
            print("grade B")
        else:
            print("grade C")
S1=student("suresh",90)
S2=student("ravi",35)

print(S1.result())
print(S2.result())
S1.curve_marks(30)

print(S2.result())
S1.update_marks(S1.marks)
print(S2.result())


