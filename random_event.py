#Mark random spots on map as an emergency
#Generating random points (maybe using nearest node) to create accidenct, where the accidents will also be in a dictionary with XY and the lvl of accident 1-3 for how urgent it is
#Arrival time should be counted from the lenght of the whole trip with the A* algorithm.\
import random
import osmnx as ox

from A_star import astar
from hospitals import creating_hospitals

class RandomEvent:
    def __init__(self, event_id, severity, location, arrival_time, status, hospital_id):
        self.id = event_id
        self.severity = severity
        self.location = location
        self.arrival_time = arrival_time
        self.status = status
        self.hospital = hospital_id

    def __repr__(self):
        return (
            f"RandomEvent(id={self.id}, severity={self.severity}, location={self.location}, arrival_time={self.arrival_time}, status={self.status}, hospital_id={self.hospital_id})"
        )

def random_event(G, number):
    nodes = list(G.nodes())
    events = []

    for i in range(number):
        location = random.choice(nodes)
        event = RandomEvent(event_id=i+1, severity=random.randint(1, 3), location=location, arrival_time=0, status="waiting", hospital_id="")
        events.append(event)
    return events