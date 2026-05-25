'''Create a class Employee with:
•	instance attributes: name, base_salary
•	class variable: bonus_rate = 0.1
•	instance method: final_salary() → base_salary + (base_salary × bonus_rate)
•	class method: update_bonus(cls, new_rate) → updates bonus for all employees
•	static method: is_valid_salary(sal) → checks if salary > 0
Create two employees, show final salaries, update bonus rate, and show again.'''


class Employee:
    bonus_rate=0.1

    def __init__ (self,name,base_salary):
        self.name=name
        self.base_salary=base_salary
    def final_salary(self):
        self.base_salary=self.base_salary+(self.base_salary*self.bonus_rate)

    @classmethod
    def update_bonus(cls,new_rate):
        cls.bonus_rate=new_rate
    @staticmethod
    def is_valid_salary(sal):
        if sal>0:
            return "True"
        return "False"
E=Employee("somu",-500000)
E1=Employee("suresh",90000)
E.final_salary()
E1.final_salary()
E.update_bonus(0.2)
E.is_valid_salary(E.base_salary)
print(E.is_valid_salary(E.base_salary))
print(E1.final_salary())
print(E.update_bonus(0.2))







