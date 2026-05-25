class Product:
    def _init_(self, name, price, quantity):
        self.name = name
        self.__price = price
        self.__quantity = quantity

    def get_price(self):
        return self.__price

    def get_quantity(self):
        return self.__quantity


class Warehouse:
    count = 0

    def _init_(self):
        self.products = {}
        Warehouse.count += 1

    def add_product(self, product):
        self.products[product.name] = product

    # len()
    def _len_(self):
        return len(self.products)

    # in operator
    def _contains_(self, item):
        return item in self.products

    # + operator
    def _add_(self, other):
        new_wh = Warehouse()
        new_wh.products = {**self.products, **other.products}
        return new_wh

    @classmethod
    def total_warehouses(cls):
        return cls.count


# Example
p1 = Product("Pen", 10, 100)
p2 = Product("Book", 50, 40)

w1 = Warehouse()
w1.add_product(p1)

w2 = Warehouse()
w2.add_product(p2)

w3 = w1 + w2

print(len(w3))
print("Pen" in w3.products)
print("Total Warehouses:", Warehouse.total_warehouses())