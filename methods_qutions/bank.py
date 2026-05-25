'''Create a class BankAccount with:
•	class variable bank_name
•	instance variables holder and balance
•	instance method deposit(amount)
•	class method change_bank_name(cls, new_name)
•	static method validate_amount(amount) → returns True if amount > 0
Show transactions and how static + class methods work together.'''

class Bankaccount:
    bank_name="sbi"

    def __init__(self,holder,balance):
        self.holder=holder
        self.balance=balance
    def deposit(self,amount):
        self.balance+=amount
    @classmethod
    def change_bank_name(cls,new_name):
        cls.bank_name=new_name
    @staticmethod
    def validate_amount(amount):
        if amount>0:
            return "true"
        return "false"

obj=Bankaccount("Harshi",2000)
'''obj1=Bankaccount("Harshi",2000)'''
obj.deposit(20000)
print(obj.balance)
obj.change_bank_name("Union")
print(obj.bank_name)
print(obj.validate_amount(22000))