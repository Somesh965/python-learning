'''Create a class Course that:
•	Tracks total courses created.
•	Each course has a title, duration, and enrolled_students.
•	Provides a method to enro>ll a new student.
•	Allows updating the minimum duration for a valid course across all instances.
•	Has a static function to check if a given duration is realistic (not negative, not too large).
Demonstrate:
1.	Creating multiple courses.
2.	Enrolling students.
3.	Updating minimum duration and checking durations.'''
class course:
    total_courses=2
    min_duration=2
    def __init__(self,title,duration,enrolled_students):
        self.title=title
        self.duration=duration
        self.enrolled_students=enrolled_students
    def enroll(self):
        self.total_courses=self.total_courses+1
    @classmethod
    def updating_duration(cls,new_duration):
        cls.min_duration=new_duration
    @staticmethod
    def check_duration(min_duration):
        if min_duration>0 or min_duration<100:
            return "True"
        return "False"
C1=course("python",2,5)
C2=course("java",3,6)
C3=course("sql",1,4)
print(C1.title)
print(C1.duration)
print(C1.enrolled_students)
print(C1.check_duration(C1.duration))
print(course.updating_duration(501))
print(C1.title)
print(C1.duration)
print(C1.enrolled_students)
print(C1.check_duration(C1.duration))






