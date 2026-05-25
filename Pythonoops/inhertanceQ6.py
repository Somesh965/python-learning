'''Create class University with a class variable and a class method. Inherit it
into class College and access the parent’s class variable from the child class.'''

class University:
    university_name="andhra university"
    @classmethod
    def access(cls):
        print("college of")
class College(University):
    @classmethod
    def access(cls):
        super().access()
        print("university")

c=College()
print(c.university_name)
c.access()

