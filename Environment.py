from Species import species

from numpy.random import normal

class environment:
    def __init__(self, list_of_species: list[species], sig_species_cap,
                 sig_rep, sig_death, sig_mutate):
        self.sig_rep = sig_rep
        self.sig_death = sig_death
        self.sig_mutate = sig_mutate
        self.list_of_species = list_of_species
        self.sig_species_cap = sig_species_cap

        self.organism_count = 0
        for species_temp in list_of_species:
            self.organism_count += species_temp.number 
        pass

    def update(self):
        """
        Update number of species for each species and also mutate species.
        """
        
        organism_count = 0

        for species_temp in self.list_of_species:

            #update number of species
            species_temp.update_number(self.organism_count)
            
            if species_temp.number == 0:
                self.list_of_species.remove(species_temp)
            
            else:
                organism_count += species_temp.number
                #for each mutation, create a new species
                for i in range(species_temp.mutations(self.organism_count)):
                    rep_rate = max(0, normal(species_temp.rep_rate, self.sig_rep))
                    death_rate = max(0, normal(species_temp.death_rate, self.sig_death))
                    mutate_rate = max(0, normal(species_temp.mutate_rate, self.sig_mutate))
                    species_cap = max(1e-3, normal(species_temp.species_cap, self.sig_species_cap))
                
                    new_species = species(f"{len(self.list_of_species) + 1}", 1, species_cap,
                                        rep_rate, death_rate, mutate_rate)
                    


                    self.list_of_species.append(new_species)


