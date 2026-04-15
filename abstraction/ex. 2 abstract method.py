from abc import ABC, abstractmethod
class payment(ABC):
    @abstractmethod
    def pay(self):
        pass

class UPI(payment):
    def pay(self):
        print("payment is done through UPI")

class CreditCard(payment):
    def pay(self):
        print("amount is credited")

class DebitCard(payment):
    def pay(self):
        print("amount is debited")

u = UPI()
u.pay()

c = CreditCard()
c.pay()

d = DebitCard()
d.pay()