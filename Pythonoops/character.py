class character:
    max_health=100
    def __init__(self,health):
        self.__health=health
    def damage(self,points):
        if(self.__health>points):
            self.__health-=points
    def heal(self,points):
        self.__health+=points
        if (self.__health > points):
            self.__health=character.max_health

    def __add__(self, points):
        self.heal(points)
        return self
    @property
    def health(self):
        return self.__health
obj=character(100)
obj.damage(20)
print(obj.health)
obj+10
print(obj.health)






