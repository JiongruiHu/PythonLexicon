"""
This module defines the base class Animal and its subclasses Herbivores, Carnivores, Mammal, Bird.
"""
from abc import ABC, abstractmethod
import random
class Animal(ABC):
    def __init__(self,name: str="", age: int=0, species: str="", **kwargs):
        super().__init__(**kwargs)
        self.name = name
        self.age = age
        self._species = species
        self._energylevel = 100
    
    @abstractmethod
    def make_sound(self):
        pass
    
    @abstractmethod
    def eat(self): 
        pass
    
    @abstractmethod
    def play(self):
        pass

    @property
    def species(self):
        return self._species
    @property
    def energylevel(self):  
        return self._energylevel
    
    @energylevel.setter
    def energylevel(self, level: int):
        if level < 0:
            raise ValueError("Energy cannot be negative")
        self._energylevel = level  
        
    @abstractmethod     
    def interact(self, other):
        pass
            
    def rest(self): # rest for duration in hours, rest 1 hour increases energy by 20
        self._energylevel = min(self._energylevel + 20, 100)
        print(f"{self.species} {self.name} is resting and regained energy to {self.energylevel}.")

    def move(self, energy:int = 0): # move for time in hours, 1 hour decreases energy by 15
        while self.energylevel - 45 <= 0:
            print(f"{self.species} {self.name} is too tired and need to rest!")
            self.rest()
        self.energylevel = max(self.energylevel - 15 - energy, 0) 
        print(f"{self.species} {self.name} has energy level: {self.energylevel}.")
            
                    
# Herbivores eat only plants as their primary food source.
class Herbivores(Animal):
    def eat(self):
        self.energylevel = min(self.energylevel + 5, 100)
    diet = "plants"

# Carnivores eat only meat as their primary food source.
class Carnivores(Animal):
    def eat(self):
        self.energylevel = min(self.energylevel + 10, 100)
    diet = "meat"

class Mammal(Animal):
    fur_color = ""   
            
class Bird(Animal):
    def fly(self):   
        self.move() 
        print(f"{self.species} {self.name} is flying!")

class Giraffe(Herbivores, Mammal):
    def __init__(self, name: str="", age: int=0, **kwargs):
        super().__init__(
            name=name, age=age, species=self.__class__.__name__, **kwargs)
        
    def make_sound(self):
        print("Giraff is a very silent animal!")
        
    def eat(self):
        print(f"Giraff {self.name} is eating leaves from tall trees!")
        super().eat()  
    
    def walk(self): # walk for duration in hours
        print(f"Giraff {self.name} is walking around!")
        self.move()
        
    def run(self): 
        print(f"Giraff {self.name} is running fast!")
        self.move(20)   
        
    
    def play(self): 
        self.eat()
        self.walk()
        self.run() 
           
    def interact(self, other:Animal):
        if isinstance(other, self.__class__):
            print(f"Giraffe {self.name} is playing with fellow Giraffe {other.name}.")
            self.move()
            other.move()
        print(f"Giraffe {self.name} is peacefully grazing with {other.species} {other.name}.")
            
class Elephant(Herbivores, Mammal):
    def __init__(self,name: str="", age: int=0, **kwargs):
        super().__init__(
            name=name, age=age, species=self.__class__.__name__, **kwargs)
        
    def make_sound(self):
        print("Trumpet Trumpet!")
        
    def eat(self):
        print(f"Elephant {self.name} is eating grass!")
        super().eat()
    
    def walk(self): 
        print(f"Elephant {self.name} is walking around!")
        self.move()
              
    def spray_water(self):
        if self.energylevel - 50 <= 0:
            print(f"Elephant {self.name} is too tired to spray water and resting!")
            self.rest()
        else:
            print(f"Elephant {self.name} is spraying water with its trunk!")
            self.energylevel -= 10
    
    def play(self):
        self.spray_water()
        self.walk()
    
    def interact(self, other:Animal):
        if isinstance(other, self.__class__):
            print(f"Elephant {self.name} is playing with fellow Elephant {other.name}.")
            self.move()
            other.move()
        print(f"Elephant {self.name} is peacefully grazing with {other.species} {other.name}.")
    
        
class Panda(Herbivores, Mammal):
    def __init__(self,name: str="", age: int=0, **kwargs):
        super().__init__(
            name=name, age=age, species=self.__class__.__name__, **kwargs)
               
    def make_sound(self):
        print("Panda makes a bleating sheep-liking sound!")
        
    def eat(self):
        print(f"Panda {self.name} is eating bamboo!")
        super().eat()
    
    def walk(self): # walk for duration in hours
        print(f"Panda {self.name} is walking around!")
        self.move()    
            
    def roll(self): # roll for duration in hours
        if self.energylevel - 45 <=0:
            print(f"Panda {self.name} is too tired to roll around!")
            self.rest()              
        else:
            print(f"Panda {self.name} is rolling around!")
            self.move(10)      
               
    def play(self):             
        self.roll()
        self.walk()
    
    def interact(self, other:Animal):
        if isinstance(other, self.__class__):
            print(f"Panda {self.name} is playing with fellow Panda {other.name}.")
            self.move()
            other.move()
        print(f"Panda {self.name} is peacefully grazing with {other.species} {other.name}.")
        
class Lion(Carnivores, Mammal):
    def __init__(self,name: str="", age: int=0, **kwargs):
        super().__init__(
            name=name, age=age, species=self.__class__.__name__, **kwargs)
        self.is_predator = True
    
    def make_sound(self):
        print(f"{self.species} {self.name} Roarrrr!")
    
    def eat(self):
        print(f"Lion {self.name} is eating meat!")
        super().eat()
               
    def jump(self): # jump for duration in hours
        if self.energylevel - 45 <=0:
            print(f"Lion {self.name} is too tired to jump!")
        else:
            self.move(15)
            print(f"Lion {self.name} is jumping!")
            
    def play(self): # run for duration in hours
        self.jump()
        self.make_sound()
        
    def interact(self, other:Animal):
        if isinstance(other, self.__class__):
            print(f"Lion {self.name} is playing with fellow Lion {other.name}.")
            other.move(10)
            self.move(10)
        elif isinstance(other, Herbivores):
            print(f"Lion {self.name} is hunting {other.species} {other.name}!")
            other.move(20)
            self.move(20)
        else:
            print(f"Lion {self.name} is observing {other.species} {other.name}.")
        
class Parrot(Carnivores, Bird):
    def __init__(self,name: str="", age: int=0, can_talk: bool=True, **kwargs):
        super().__init__(
            name=name, age=age, species=self.__class__.__name__, **kwargs)
        self._can_talk = can_talk
    @property
    def can_talk(self):
        return self._can_talk
    
    def make_sound(self): # say some random phrases
        ran_phrase = ["Hello!", "I am Pretty!", "Happy!", "Who's a good bird?"]
        ran = random.randint(0, len(ran_phrase)-1)
        print (f"Parrot {self.name} says: {ran_phrase[ran]}")
        
    def eat(self):
        print(f"Parrot {self.name} is eating seeds and fruits!")
        super().eat()
        
    def talk(self, phrase: str): # repeat what the visitor says
        if self.can_talk:
            print(f"{self.species} {self.name} says: {phrase}")
        else:
            self.make_sound()
            print("This Parrot is not very smart!")
    
    def play(self):
        self.fly()
        self.make_sound()
        
    def interact(self, other:Animal):
        if self.can_talk:   
            print(f"{self.name} says Hello to {other.name}!")
       

class Eagle(Carnivores, Bird):
    def __init__(self, name="", age=0, **kwargs):
        super().__init__(
            name=name, age=age, species=self.__class__.__name__, **kwargs)
        self.is_predator = True
            
    def make_sound(self):
        print(f"{self.species} {self.name} Screech!")
   
    def eat(self):
        print(f"Eagle {self.name} is eating fish!")
        super().eat()
        
    def catch_fish(self):
        self.fly()  # flying to catch fish
        print(f"{self.species} {self.name} is catching fish!")
        super().eat()
        
    def play(self):
        self.catch_fish()
        print(f"{self.species} {self.name} is soaring in the sky!")   
        
    def interact(self, other:Animal):
        if isinstance(other, self.__class__):
            print(f"Eagle {self.name} is playing with fellow Eagle {other.name}.")
            self.move(10)
            other.move(10)  
        elif isinstance(other, Herbivores):
            print(f"Eagle {self.name} is hunting {other.species} {other.name}!")
            other.move(20)
            self.move(20)
        else:
            print(f"Eagle {self.name} is observing {other.species} {other.name}.")
        
class Penguin(Carnivores, Bird):
    def __init__(self,name="", age=0, **kwargs):
        super().__init__(
            name=name, age=age, species=self.__class__.__name__, **kwargs)
    
    def make_sound(self):
        print(f"Penguin {self.name} makes a braying donkey-liking sound!")
    
    def eat(self):
        print(f"Penguin {self.name} is eating fish!")
        super().eat()
        
    def swim(self): # swim for duration in minutes
        print(f"{self.species} {self.name} is swimming!") 
        self.move(5) 
                 
    def slide(self): 
        print(f"{self.species} {self.name} is sliding on the ice!")
        self.move(2)   
            
    def waddle(self): # waddle for duration in minutes
        print(f"{self.species} {self.name} is waddling on the land!")
        self.move()   
              
    def play(self):
        self.waddle()
        self.slide()    
        self.swim()
    
    def interact(self, other:Animal):
        if isinstance(other, self.__class__):
            print(f"Penguin {self.name} is playing with Penguin {other.name}.")
            self.move(10)
            other.move(10)
        print(f"Penguin {self.name} is chirping along with {other.species} {other.name}.")
        

