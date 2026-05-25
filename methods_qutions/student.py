#Create a class Student with instance attributes name and marks.
#Add an instance method is_passed() that returns True if marks > 40.
#Then create 2 student objects and print whether each has passed or failed.


class student:
    marks=40
    def __init__(self,name,marks):
        self.name=name
        self.marks=marks
    def is_passed(self,marks):
        if marks>40:
            print("passed")
        else:
            print("failed")

s1=student("somesh",20)
s2=student("ravi",60)
print(s1.marks)