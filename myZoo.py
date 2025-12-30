from ZooSystemClass import *
from ZooSystemBaseClass import *


if __name__ == "__main__":
    
    animals = [
        Lion(name = "Leo", age = 5),
        Lion(name = "Simba", age = 2),
        Panda(name = "Ming Ming", age = 4),
        Elephant(name="Ada", age = 10),
        Giraffe(name = "LongNeck", age = 7),
        Penguin(name = "Pingu", age = 3),
        Penguin(name = "Tux", age = 4),
        Eagle(name="Sky King", age = 4),
        Parrot(name = "Supid Po", age = 2, can_talk = False),
        Parrot(name = "Smartie", age = 5)]
    
    simulation_days = 2 # simulate for 3 days
    simulator = ZooSimulation(animals=animals)
    executer = ZooExecuter(simulator=simulator)
    executer.simulation_days(simulation_days)
    # simulator.animals[0].play()
    # print(simulator.animals[0].energylevel)
    # simulator.animals[0].eat()
    # print(simulator.animals[0].energylevel)
                    

   
    
