from abc import ABC, abstractmethod
class bank(ABC):
    def __init__(self):
        self.__balance = 1000
        
    @abstractmethod
    def withdraw(self):
        pass

class ATM(bank):
    
    def withdraw(self):
        print("withdraw from ATM")

class online(bank):
    def withdraw(self):
        print("withdraw using online banking")

a = ATM()
a.withdraw()
c = online()
c.withdraw()