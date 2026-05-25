from abc import ABC, abstractmethod

class PaymentMethod(ABC):

    def _init_(self, balance):
        self.__balance = balance

    @property
    def balance(self):
        return self.__balance

    @abstractmethod
    def pay(self, amount):
        pass

    @abstractmethod
    def validate(self):
        pass

    def _add_(self, other):
        return self.balance + other.balance


class CardPayment(PaymentMethod):

    def pay(self, amount):
        print("Paid", amount, "using Card")

    def validate(self):
        print("Card validated")


class WalletPayment(PaymentMethod):

    def pay(self, amount):
        print("Paid", amount, "using Wallet")

    def validate(self):
        print("Wallet validated")


class UPIPayment(PaymentMethod):

    def pay(self,amount):
        print("Paid", amount, "using UPI")

    def validate(self):
        print("UPI validated")


# Polymorphism
payments = [
    CardPayment(500),
    WalletPayment(300),
    UPIPayment(700)
]

for p in payments:
    p.validate()
    p.pay(100)

# split payment
p1 = CardPayment(500)
p2 = WalletPayment(300)

print("Total Balance:", p1 + p2)