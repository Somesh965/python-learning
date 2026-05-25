class Product:
    discount = 0   # shared discount

    def __init__(self, pid, price):
        self.id = pid
        self.__price = price   # private price

    # Getter
    def get_price(self):
        return self.__price

    # Setter
    def set_price(self, new_price):
        if new_price > 0:
            self.__price = new_price

    def final_price(self):
        return self.__price - (self.__price * Product.discount / 100)


class Cart:

    def __init__(self):
        self.__products = []

    # add product
    def add(self, product, qty=1):
        for i in range(qty):
            self.__products.append(product)

    # operator overloading +
    def __add__(self, product):
        self.__products.append(product)
        return self

    # operator overloading -
    def __sub__(self, product):
        if product in self.__products:
            self.__products.remove(product)
        return self

    # count items
    def __len__(self):
        return len(self.__products)

    def total(self):
        total = 0
        for p in self.__products:
            total += p.final_price()
        return total


class Order:

    def __init__(self, cart):
        self.products = cart._Cart__products.copy()  # snapshot

    def __str__(self):
        return f"Order with {len(self.products)} items"

    def __repr__(self):
        return f"Order({len(self.products)} items)"


# Testing

p1 = Product(101, 100)
p2 = Product(102, 200)

Product.discount = 10

cart = Cart()

cart.add(p1,2)
cart = cart + p2
cart = cart - p1

print("Items in cart:", len(cart))
print("Total price:", cart.total())

order = Order(cart)

print(order)
print(repr(order))