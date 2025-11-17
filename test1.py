from numpy.random import poisson
import numpy as np
import matplotlib.pyplot as plt

from Species import species
from Environment import environment

blue_species = species("blue_blob", number=100, species_cap=200, creation_rate=0, rep_rate=0.2, death_rate=0.15, mutate_rate=0.01)
list_of_species = [blue_species]

sig_rep = 0.05
sig_death = 0.05
sig_mutate = 0.001
sig_species_cap = 5

my_environment = environment(list_of_species, sig_species_cap, sig_rep, sig_death, sig_mutate)


numbers_at_times = []

max_time = 100
time_steps = np.linspace(0, max_time, max_time +1)
for time_step in time_steps:
    print(time_step)
    my_environment.update()

print(len(my_environment.list_of_species))

for species_temp in my_environment.list_of_species:
    plt.plot(time_steps[-len(species_temp.number_history)+1:], species_temp.number_history[:-1])

plt.ylabel('number count of species')
plt.xlabel('time step')
plt.show()

