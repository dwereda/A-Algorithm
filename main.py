from hospitals import creating_hospitals
from ambulance import creating_ambulances
from random_event import random_event
from A_star import astar
import osmnx as ox


#Optimization engine 

G = ox.load_graphml("data/siedlce.graphml")

hospitals = creating_hospitals(G)
ambulances = creating_ambulances(hospitals, 2)
emergencies = random_event(G, 4)

ambulance_speed_mm = (50 * 1000) / 60

#W ambulance zmieniać arival time w zależności od danego procesu waiting, arived, dostarczone
#Dodawanie current emergency id
#W zależności od szpitala sprawdzanie który będzie najszybciej itd
#Albo zrobić jedną funkcję która oblicza najszybszy czas dla danej karetki, sprawdza dla obu szpitali, wybiera najlepszy, po czym oblicza jego czas

def Dispatcher():
    #Dispatcher find available ambulances
    for emergency in emergencies:
        available_ambulances = [ambulance for ambulance in ambulances
                          if ambulance.status == "available" and ambulance.current_emergency == None]

    #Dispatcher needs to look which ambulance has the fastest road to the emergency
        best_ambulance = None
        min_time = float("inf")

        for ambulance in available_ambulances:
            _, travel_time = astar(start=ambulance.location, end=emergency.location, G=G)
            if travel_time < min_time:
                min_time = travel_time
                best_ambulance = ambulance

    #Then it needs to apoint the emergency id to the ambulance
        if best_ambulance is not None:
            best_ambulance.current_emergency = emergency.id
            best_ambulance.status = "busy"
            emergency.status = "assigned"
            emergency.hospital = ambulance.hospital_id
            print(best_ambulance, emergency)
    #It should do it in a loop
print(Dispatcher())

def SimulationEngine():
    pass

#Stress test it, like 50 accidents with 12 ambulances, where to go firs and all that 

#Give the result as a table and a map of the top 10 first spots that they should go.

#In the table there is supposed to be a time to get there, and from there to hospital, and overall time.



#TODO:
#1. Error handling
#2. .sys added for less compexcity