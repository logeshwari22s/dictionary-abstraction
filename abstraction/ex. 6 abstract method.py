from abc import ABC, abstractmethod
class notification(ABC):
   @abstractmethod
   def start(self):
    pass
class email(notification):
   def start(self):
     print("susseccfully email is send")
class SMS(notification):
  def start(self):
    print("susseccfully SMS is send")
class Whatsapp(notification):
  def start(self):
    print("susseccfully Whatsapp text is send")
e=email()
e.start()
s=SMS()
s.start()
w=Whatsapp()
w.start()