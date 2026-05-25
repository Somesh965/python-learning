class CoffeeMenu:
    def __init__(self):
        self.water =500
        self.coffee_beans =100
        self.cost_per_cup =10

    def deduct_resources(self):
        if self.water >= 50 and self.coffee_beans >= 10:
            self.water -= 50
            self.coffee_beans -= 10
            return True
        return False
class CoffeeMachine(CoffeeMenu):

    def __init__(self, machine_name):
        super().__init__()
        self.machine_name = machine_name
        self.__total_amount = 0
        self.__cups_sold = 0

    def make_coffee(self):
        if self.deduct_resources():
            self.__cups_sold += 1
            self.__total_amount += self.cost_per_cup
            print("Coffee made")
        else:
            print("Not enough resources")

    def __str__(self):
        return f"{self.machine_name} sold {self.__cups_sold} cups"

    def __repr__(self):
        return f"Machine({self.machine_name})"

    def __len__(self):
        return self.water // 50

    def __add__(self, other):
        total_cups = self.__cups_sold + other.__cups_sold
        total_amount = self.__total_amount + other.__total_amount
        return total_cups, total_amount


# Testing

m1 = CoffeeMachine("Machine1")
m2 = CoffeeMachine("Machine2")

m1.make_coffee()
m1.make_coffee()
m2.make_coffee()

print(m1)

print("Remaining cups:", len(m1))

print("Combined:", m1 + m2)