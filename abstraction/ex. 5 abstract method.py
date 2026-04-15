from abc import ABC, abstractmethod
class order(ABC):
    def __init__(self):
        self.__balance = 1000
        
    @abstractmethod
    def place_order(self):
        pass

class amazon(order):
    
    def place_order(self):
        print("order has placed in amazon")

class flipkart(order):
    def place_order(self):
        print("order has placed in amazon")

a = amazon()
a.place_order()
f = flipkart()
f.place_order()