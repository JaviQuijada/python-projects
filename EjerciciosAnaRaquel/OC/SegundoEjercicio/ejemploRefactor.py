from abc import ABC, abstractmethod


class atackManager(ABC):
    @abstractmethod
    def attack(self, superhero):
        pass


# Implementacion concretas
class PunchAttack(atackManager):
    def attack(self,superhero):
        return f"{superhero.name} attacks with a powerfull punch!!!" 


class LaserAttack(atackManager):
    def attack(self, superhero):
        return f"{superhero.name} attacks with a long laser!!!" 
    

class FireballAttack(atackManager):
    def attack(self, superhero):
        return f"{superhero.name} attacks with a big fire ball!!!"
    

class IceballAttack(atackManager):
    def attack(self, superhero):
        return f"{superhero.name} attacks with a big ice ball!!!"    


class Superhero:
    def __init__(self, name, health, atackManager) -> None:
        self.name = name
        self.health = health
        self.atackManager = atackManager

    def attack(self):
        return self.atackManager.attack(self)    
             


class Game:
    def __init__(self) -> None:
        self.superhero = []

    def add_superhero(self, superhero):
        self.superhero.append(superhero)

    def superhero_action(self):
        for superhero in self.superhero:
            print(superhero.attack()) 


game = Game()
superman = Superhero("Superman", 100, PunchAttack())
cyclops = Superhero("Cyclops", 80, LaserAttack())
fireman = Superhero("Fireman", 120, FireballAttack())
iceman = Superhero("Iceman", 90, IceballAttack())


game.add_superhero(superman)
game.add_superhero(cyclops)
game.add_superhero(fireman)
game.add_superhero(iceman)


game.superhero_action()