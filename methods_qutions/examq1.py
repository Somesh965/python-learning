class Ticket:
    service_fee=100
    def __init__(self,ename,snum,base_price):
        self.ename=ename
        self.snum=snum
        self.base_price=base_price
    def final_price(self):
        return self.base_price+self.service_fee
    @classmethod
    def change_service_fee(cls,new_sf):
        cls.service_fee=new_sf
    @staticmethod
    def check_seat(snum):
        if snum>0:
            return "True"
        return "False"
T1=Ticket("varanasi",56,10000)
T2=Ticket("sprit",10,100000)
print(T1.final_price())
T1.change_service_fee(1000)
print(Ticket.check_seat(T2.snum))
print(T2.final_price())


