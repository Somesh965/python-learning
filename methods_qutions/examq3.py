class sensor:
    cali_fact=0.1
    def __init__(self,sensor_id,raw_value):
        self.sensor_id=sensor_id
        self.raw_value=raw_value
    def calibrated_value(self):
        return self.raw_value+self.cali_fact
    @classmethod
    def update_cal(cls,new_cal):
        cls.cali_fact=new_cal
    @staticmethod
    def check_raw(rv):
        if rv>50 and rv<100:
            return "True"
        return "False"
S1=sensor("temp",30)
S2=sensor("price",100)
