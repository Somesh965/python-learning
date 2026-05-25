'''Create class Employee with an instance method salary(). Create class
Manager(Employee) that overrides salary() and adds an incentive. Demonstrate
both outputs.'''
from email.policy import EmailPolicy


class Employee:
    def salary(self,base_salary):
        self.base_salary=base_salary
        print("Employee salary",base_salary)
class Manager(Employee):
    def salary(self,base_salary,incentive):
        super().salary(base_salary)
        #return self.base_salary+self.incentive
        total=base_salary+incentive
        print("Empolyee total salare",incentive)
m=Manager()
m.salary(50000,5000)

