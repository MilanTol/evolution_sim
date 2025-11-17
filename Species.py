import numpy as np
from numpy.random import poisson

class species:
    def __init__(self, name: str, number: int, species_cap: int,
                rep_rate: float, death_rate: float, mutate_rate: float, creation_rate: float = 0):
        self.name = name
        self.init_number = number
        self.number = number
        self.species_cap = species_cap
        self.rep_rate = rep_rate
        self.death_rate = death_rate
        self.mutate_rate = mutate_rate
        self.creation_rate = creation_rate
        self.number_history = [number]
        pass


    def name(self) -> str:
        """
        returns name of species
        """
        return self.name


    def update_number(self, organism_count: int):
        """
        updates the total number of species based on all its rates
        """
        
        creations = poisson(self.creation_rate)

        cap_factor = (1 - organism_count/self.species_cap)
        reproductions = poisson(cap_factor * self.number * self.rep_rate)
        deaths = min(self.number, poisson(self.number * self.death_rate))

        Delta_N = creations + reproductions - deaths

        self.number += Delta_N

        if self.number < 0:
            print("reproductions", reproductions)
            print("deaths", deaths)
            
            print("wtf")


        self.number_history.append(self.number)


    def reset(self):
        """
        sets self.number of the species back to its initial self.number
        """
        self.number = self.init_number
        self.number_history = []


    def mutations(self, organism_count: int) -> int:
        """
        returns a int with number of new species that are being formed by mutations
        """
        cap_factor = (1 - organism_count/self.species_cap)

        return poisson(cap_factor * self.number * self.mutate_rate)




    
    
