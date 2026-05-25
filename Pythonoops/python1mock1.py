'''Create an abstract base Item and one concrete subclass Book:
• Item requires get_summary().
• Book stores title, private _metadata dict, protected _available flag. Use properties to safely
read metadata.
• Include a shared catalog_tag and a way to update it globally.
• Add a pricing method with a default parameter discount=0.
• Include str and repr.
• Add a small validator for metadata keys.
Create books, print str/repr, update shared tag, shallow copy & deepcopy the book list and
show differences.'''

from abc import ABC, abstractmethod, update_abstractmethods
import copy

class Item(ABC):
    @abstractmethod
    def get_summary(self):
        pass
class Book(Item):
    catalog="boobshop"
    def __init__(self,title,metadata_dict,available_flag):
        self.title=title
        self.__metadata_dict=metadata_dict
        self._available_flag=available_flag
    def get_summary(self):
        return f"title:{self.title}"
    @property
    def data(self):
        return self.__metadata_dict
    @classmethod
    def update(cls,new_log):
        cls.catalog=new_log
    def pricing(self,price,discount=0):
        price=price-price*discount
        return price
    def __str__(self):
        return f"Book:{self.title}"
    def __repr__(self):
        return f"Book:({self.title})"
    @staticmethod
    def validate_metadata(meta_key):
        if(len(meta_key)<2):
            return "True"
        return "False"


b=Book("the read",{"author":"nahsb","book id":"123"},"True")
print(b)
print(str(b))
print(repr(b))
print(Book.update(b.catalog))

'''print(b)
print(str(b))
print(repr(b))
print(b.validate_metadata(5))
print(Book.update())'''















