'''Create VehicleBase (abstract) and Car:
• diagnose() required by VehicleBase.
• Car stores model, protected _miles, private _log, property for miles.
• Fleet composition: fleet + car registers, len(fleet) returns count, "car in fleet" works.
• Shared service_rate affects service cost; updating affects all cars.
• str and repr with masked logs.
• Add mileage validator.
Register cars, polymorphic diagnose(), shallow-copy fleet vs deepcopy and show log
behavior.'''

from abc import ABC,abstractmethod
class vechiclebase(ABC):
    @abstractmethod
    def diagnose(self):
        pass
class car(vechiclebase):
    def __init__(self,modal,miles):
        self.modal=modal
        self._miles=miles
        self.__log=[]





