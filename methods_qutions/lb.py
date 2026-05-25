'''Create a LibraryBook class that:
• Keeps track of how many books are currently borrowed across the entire library.
• Allows each book object to track its own borrow/return status and update the global
count accordingly.
• Provides a utility function to check if a given ISBN number is correctly formatted
(e.g., 13 digits).
• Needs a function that updates a shared maximum borrowing limit enforced across all
books.
Simulate borrowing and returning books, validate ISBNs, and update borrowing limits mid
simulation.'''


class Librarybook:
    maximum_borrowed_limit=0
    borrowed=0
    def __init__(self,name,status=False):
        self.name=name
        self.status=status
        if status:
            Librarybook.borrowed+=1
    @classmethod
    def updatelimit(cls,new_limit):
        cls.maximum_borrowed_limit=new_limit
    @staticmethod
    def check(isbn):
        if len(isbn)==13:
            return "True"
        return "False"
    def borrowbook(self):
        if self.status:
            pass
        else:
            if self.maximum_borrowed_limit>self.borrowed:
                self.status=True
                Librarybook.borrowed+=1
B1=Librarybook("python",False)
B2=Librarybook("java",True)
B3=Librarybook("maths",False)
print(B1.borrowed)
B1.borrowbook()
B2.borrowbook()
B3.borrowbook()
print(B3.borrowed)
print(B1.maximum_borrowed_limit)
B1.updatelimit(3)
B1.borrowbook()
B2.borrowbook()
#B3.borrowbook()
print(B3.borrowed)
print(B1.maximum_borrowed_limit)





