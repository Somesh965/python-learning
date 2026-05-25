'''. Build a Loan class that:
•	Has a common interest rate for all loans.
•	Each object stores borrower name and principal.
•	Calculates total payable amount.
•	Provides a function to update the interest rate.
•	Provides a static function to check loan eligibility (e.g., salary > certain threshold).
Demonstrate:
1.	Creating multiple loan accounts.  print(Lone.loan_eligibility(5000))
2.	Updating interest rates.
3.	Checking eligibility and total repayment for borrowers.'''


class Loan:
    interest_rate=0.01
    def __init__(self,name,principal):
        self.name=name
        self.principal=principal
    def total_payable_amount(self):
        return self.principal+(self.principal*self.interest_rate)
    @classmethod
    def update_interest(cls,new_interest):
        cls.interest_rate=new_interest
    @staticmethod
    def loan_eligibility(salary):
        threshold=20000
        if salary>threshold:
            return "Eligible"
        return "Not Eligible"
L1=Loan("ravi",50000)
L2=Loan("sursh",10000)
print(L1.loan_eligibility(L1.principal))
print(L2.loan_eligibility(L2.principal))
print(L1.total_payable_amount())
print(L2.total_payable_amount())
print(Loan.update_interest(0.06))
print(L1.total_payable_amount())
print(L2.total_payable_amount())

