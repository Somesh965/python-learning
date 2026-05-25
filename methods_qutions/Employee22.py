'''Create an Employee class that:
•	Keeps a minimum experience required for promotion (shared across all employees).
•	Stores employee name, experience, and department.
•	Has a method to check eligibility for promotion.
•	Provides a function to update promotion criteria globally.
•	Offers a general tool that checks if a given department is valid (like “HR”, “Tech”, “Admin”).'''
from Tools.demo.eiffel import EiffelMetaClass1


class Employee:
    minimum_exp=2
    def __init__(self,name,experience,department):
        self.name=name
        self.experience=experience
        self.department=department
    def check_eligility(self):
        if self.experience>=self.minimum_exp:
            return f"{self.name} \n{self.department :} \nexprience:{self.experience} \neligibile"
        return f"{self.name} \n{self.department :} \nexprience:{self.experience} \nnot eligibile"
    @classmethod
    def update_promation(cls,new_experience):
        cls.minimum_exp=new_experience
    @staticmethod
    def check_department(department):
        if department=="Hr" or department=="tech" or department=="admin":
            print(department)
E1=Employee("suresh",4,"Hr")
E2=Employee("ravi",1,"tech")
E3=Employee("somu",2,"admin")
print(E1.check_eligility())
print(E2.check_eligility())
print(E3.check_eligility())
Employee.update_promation(3)
print(E1.check_eligility())
print(E2.check_eligility())
print(E3.check_eligility())




