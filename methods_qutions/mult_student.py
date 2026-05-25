'''Create a class Course with:
•	class variable total_students
•	instance variable student_name
•	instance method enroll() → increments total_students
•	class method show_total(cls) → prints total students
•	static method is_eligible(age) → returns True if age ≥ 18
Demonstrate enrolling multiple students and show total count.'''

class course:
    total_student=0

    def __init__(self,student_name):
        self.student_name=student_name
    def enroll(self):
        self.total_student+=1
    @classmethod
    def show_total(cls):
        return cls.total_student

    @staticmethod
    def is_eligble(age):
        if age>=18:
            return "True"
        return "False"
c1=course("hari")
c2=course("somu")
c1.enroll()
c1.enroll()
c2.enroll()
c1.enroll()
c1.enroll()
c1.enroll()
c2.enroll()
c1.enroll()
print(c1.total_student)
print(c1.total_student)
print(c1.is_eligble(25))
print(c2.is_eligble(15))

