class GameCharacter:
    def __init__(self,name,health,power):
        self.name=name
        self.health=health
        self.power=power
    def show(self):
        print(self.name,self.health,self.power)
    def attack(self,target):
        target.health=self.power
        print(f"{target.name} got hit!")
hero=GameCharacter("Hero",200,100)
villain=GameCharacter("Villian",80,15)
hero.show()
villain.show()
hero.attack(villain)
villain.show()
