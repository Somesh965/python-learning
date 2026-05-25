from abc import ABC,abstractmethod
abstractmethod()
class Notification(ABC):
    def send(self):
        pass
class Email(Notification):
    def send(self):
        print("notification")
class Sms(Notification):
    def send(self):
        print("send sms")
class Push(Notification):
    def send(self):
        print("notification")

obj=Notification()
obj1=Email()
obj2=Sms()
obj3=Push()
l=[obj,obj1,obj2,obj3]
for i in l:
    i.send()




