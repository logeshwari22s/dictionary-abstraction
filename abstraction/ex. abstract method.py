from abc import ABC, abstractmethod
class shape(ABC):
    @abstractmethod
    def start(self):
        pass

class square(shape):
    def start(self):
        print ("area of square:",40)

class circle(shape):
    def start(self):
        print("area of circle:",20)

c = square()
c.start()

b = circle()
b.start()