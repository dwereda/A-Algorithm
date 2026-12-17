from hospitals import creating_hospitals
from ambulance import creating_ambulances
from random_event import emergencies

import osmnx as ox


#Optimization engine 

#Import a map, get the data of where the hospitals are x

#Here I can use the map from osmnx for the hospitals, maybe hospitals can be representet in a dictionary. (When project gets bigger for more than one hospital) x

#Mark random spots on map as an emergency x
#Generating random points (maybe using nearest node) to create accidenct, where the accidents will also be in a dictionary with XY and the lvl of accident 1-3 for how urgent it is x
#Arrival time should be counted from the lenght of the whole trip with the A* algorithm. x

#Get the data (or make it up) for how many ambulances there are  ///
#Make it a dictionary so the id, location, status and emergency_id can be stored ///

#Stress test it, like 50 accidents with 12 ambulances, where to go firs and all that 

#Give the result as a table and a map of the top 10 first spots that they should go.

#In the table there is supposed to be a time to get there, and from there to hospital, and overall time.

G = ox.load_graphml("data/siedlce.graphml")

hospitals = creating_hospitals(G)
ambulances = creating_ambulances(hospitals, 12)
events = emergencies(G, 10)

ambulance_speed_mm = (50 * 1000) / 60

print(ambulances)
#W ambulance zmieniać arival time w zależności od danego procesu waiting, arived, dostarczone
#Dodawanie current emergency id
#W zależności od szpitala sprawdzanie który będzie najszybciej itd
#Albo zrobić jedną funkcję która oblicza najszybszy czas dla danej karetki, sprawdza dla obu szpitali, wybiera najlepszy, po czym oblicza jego czas

def SimulationEngine():
    pass

def Dispacher():
    pass