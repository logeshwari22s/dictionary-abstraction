from abc import ABC, abstractmethod
class vehical(ABC):
    @abstractmethod
    def start(self):
        pass

class car(vehical):
    def start(self):
        print("car starts with key")

class bike(vehical):
    def start(self):
        print("bike starts with kick")

c = car()
c.start()

b = bike()
b.start()