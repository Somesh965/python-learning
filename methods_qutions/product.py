'''Design a class Product that:
•	Maintains a base tax rate applicable to all products.
•	Each product has a name and base price.
•	Has a method to compute final price including tax.
•	Can change tax rate for all products using one method.
•	Includes a function to check whether a given price is valid or not (non-negative and realistic).
Demonstrate:
1.	Creating multiple products.
2.	Changing the tax rate.
3.	Showing updated prices and validity checks.'''
from venv import create

class product:
    tax_rate=0.3
    def __init__(self,name,base_price):
        self.name=name
        self.base_price=base_price
    def final_price(self):
        return self.base_price+(self.base_price * product.tax_rate)
    @classmethod
    def change_tax_rate(cls,new_tax_rate):
        cls.tax_rate=new_tax_rate
    @staticmethod
    def check_valid_price(price):
        if price>0:
            return f"{price} : True"
        return "False"
P1=product("TV",35000)
P2=product("fan",1500)
print(P1.name)
print(P1.check_valid_price(P1.base_price))
print(P2.name)
print(P2.check_valid_price(P2.base_price))
print(P1.final_price())
print(P2.final_price())
P1.change_tax_rate(0.5)
P2.change_tax_rate(0.5)
print(P1.name)
print(P1.check_valid_price(P1.base_price))
print(P2.name)
print(P2.check_valid_price(P2.base_price))
print(P1.final_price())
print(P2.final_price())




