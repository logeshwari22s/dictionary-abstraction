from abc import ABC, abstractmethod
class employee(ABC):
    @abstractmethod
    def start(self):
        pass

class developer(employee):
    def start(self):
        print("salary:",60000)

class manager(employee):
    def start(self):
        print("salary:",50000)

d = developer()
d.start()

m = manager()
m.start()