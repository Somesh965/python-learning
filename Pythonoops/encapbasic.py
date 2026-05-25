class A:
    def __init__(self):
        self.__pin=1234
    def get_pin(self,passw):    #getter method this method show output
        if passw==1234:
            return self.__pin
        return 0
    def set_pin(self,passw,new_pin):  #setter method thish using chnaging
        if passw==4521:
            self.__pin=new_pin
        else:
            print("incorrect password")
obj=A()
print(obj.get_pin(1234))
obj.set_pin(4521,6666)
print(obj.get_pin(1234))

