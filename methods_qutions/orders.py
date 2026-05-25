'''Create an Order class that:
• Maintains a shared delivery charge applicable to all orders.
• Lets each order calculate its total price based on items, item-wise prices, and whether
it qualifies for free delivery.
• Provides a helper to check whether a given area code is serviceable.
• Needs a function that updates the global delivery charge and reflects it across all
existing orders.
Your task:
Simulate multiple orders, update delivery charges, validate area codes, and compare how
total prices change before and after the update.'''


class order:
    delivery_charge=100
    def __init__(self,item,price):
        self.item=item
        self.price=price
    def check_freedelivary(self,ni):   #number
        if ni*self.price>500
            return "True"
        return "False"
    def calculate_price(self,ni):
        if self.cheak_freedelivary(ni):
            return ni*self.price
        return (ni*self)
