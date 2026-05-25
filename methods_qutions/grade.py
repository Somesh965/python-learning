'''Q10. Create a class Student with:
•	class variable passing_marks = 40
•	instance attributes name, marks
•	instance method result() → prints pass/fail using class variable
•	class method update_passing_marks(cls, new_marks)
•	static method grade_category(marks) → returns "A", "B", "C" based on score ranges
Use all three in a program that:
1.	Creates students
2.	Updates the passing criteria
3.	Displays grade category and result'''


class student:
    passing_marks=40
    def __init__(self,name,marks):
        self.name=name
        self.marks=marks
    def result(self):
        if self.marks>40:
            return "pass"
        return "fail"
    @classmethod
    def update_passing(cls,new_marks):
        cls.passing_marks=new_marks
        print(f"Passing msarks updated : {cls.passing_marks}")
    @staticmethod
    def grade_category(marks):
        if marks>=90:
            return "A grade"
        elif marks>=60:
            return "B grade"
        return "C grade"
s=student("somesh",50)
s1=student("ragu",35)
s2=student("ram",90)
print(s.result())
s.grade_category(s.marks)
s.update_passing(50)
print(s.marks)
s1.grade_category(s.marks)
s1.update_passing(30)
print(s1.marks)
print(s1.result())










