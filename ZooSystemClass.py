from ZooSystemBaseClass import Animal
import random
"""
This module defines visitor interactions and the zoo simulation system.
"""

class Visitor:
    def __init__(self,num):
        self.name = "Visitor" + num
        
    def feed_animal(self, animal: Animal):
        print(f"{self.name} is feeding {animal.species} {animal.name}.")
        animal.eat()
        
    def watch_animal(self, animal: Animal):
        print(f"{self.name} is watching {animal.name}.")
        animal.make_sound()

class ZooSimulation:
    def __init__(self, animals: list = None):
        self.animals = animals
        self.visitors = []
        self.open_areas = []
        self._species = self.get_species()
        
    def get_species(self):
        species_set = set()
        for animal in self.animals:
            species_set.add(animal.species)
        return list(species_set)
    
    def animal_feed(self):
        for animal in self.animals:
            animal.eat()
            
    def animal_interact(self):  
        
        for _ in range(len(self.animals)):
            a, b = random.sample(self.animals, 2)
            a.interact(b)
                
    def animal_event(self):
        # randomly select an animal to perform a special event  
        show_species = random.choice(self.open_areas)
        show_animals = [a for a in self.animals if a.species == show_species]
        print(f"Special event: {show_species} show!")
        animal = next((a for a in show_animals if a.species == show_species), None)
        if animal:
            visitor = random.choice(self.visitors)
            visitor.feed_animal(animal)
        for animal in show_animals: 
            animal.play()    
            
    def open_zoo(self):
        random.shuffle(self._species)# Generate random animal species areas which visitors can visit
        num_areas = random.randint(1, len(self._species))
        self.open_areas = self._species[:num_areas]
        num_visitors = random.randint(1, 5)# Generate random number of visitors between 1 and 5
        self.visitors = [Visitor(str(i+1)) for i in range(num_visitors)]
                   
    def close_zoo(self):
        self.visitors = [] # all visitors leave, empty the list
        self.open_areas = [] # close all open areas
        for animal in self.animals: # animals rest and regain energy
            
            animal.energylevel = 100
           
    def add_animal(self, animal: Animal):
        self.animals.append(animal)
        print(f"We have added {animal.age} years old {animal.name}to the zoo.")
    
    def animal_energy_status(self):
        for animal in self.animals:
            if animal.energylevel < 100:
                print(f"{animal.species} {animal.name} has energy level: {animal.energylevel}.")
        print("All other animals have full energy.")

class ZooExecuter:
    def __init__(self, simulator: ZooSimulation):
        self.simulator = simulator
        
    def simulation_days(self,days:int=1):
        for day in range(days):
            print(f"--- Day {day+1} ---")
            self.simulator.animal_feed()
            print("All animals have eaten their food.\n")
            print("Welcome to the Zoo! Now opening the zoo for visitors.")
            self.simulator.open_zoo()
            print(f"The open areas for visitors today are: {', '.join(self.simulator.open_areas)}.")
            print(f"Wow, there are {len(self.simulator.visitors)} visitors today!\n")
            if day%2 == 1:
                print(f"Special event on day {day+1}: \n")
                self.simulator.animal_event()
            else:
                self.simulator.animal_interact()
            self.simulator.animal_energy_status()
            self.simulator.close_zoo()
            
            print("The zoo is now closed. All the animals are sleeping.")
            print(f"--- End of Day {day+1} ---")
            print("\n")
        

        

