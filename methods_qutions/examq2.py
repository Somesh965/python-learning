class subscription:
    total_subs=0
    def __init__(self,user_name,monthly_cost):
        self.user_name=user_name
        self.monthly_cost=monthly_cost

    def annual_cost(self):
        return monthly_cost*12
    def inflation_cost(self):
        self.monthly_cost=self.monthly_cost*1.1
    @staticmethod
    def check_monthly(mc):
        if mc>0:
            return "True"
        return "False"
