'''
Magic Methods in Python
__init__ : This method is called when an object is created. It initializes the object's attributes.
__str__ : This method is called when the str() function is called on an object.
__repr__ : This method is called when the repr() function is called on an object.
__add__ : This method is called when the + operator is used on two objects.
__sub__ : This method is called when the - operator is used on two objects.
__mul__ : This method is called when the * operator is used on two objects.
__len__ : This method is called when the len() function is called on an object.
__getitem__ : This method is called when an item is accessed using the [] operator.
__setitem__ : This method is called when an item is set using the [] operator.
__delitem__ : This method is called when an item is deleted using the [] operator.
__call__ : This method is called when an object is called as a function.
'''

class Book:
    def __init__(self,title ,price):
        self.title=title
        self.price=price

    def __str__(self):
        return f"Book title :{self.title}\nBook price :{self.price}"
book1=Book("Python Programming", 320)
print(book1)