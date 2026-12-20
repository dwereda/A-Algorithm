import osmnx as ox

class Hospitals:

    def __init__(self, hospital_id, hospital_node):
        self.id = hospital_id
        self.location = hospital_node

    def __repr__(self):
        return (
            f"Hospital(id={self.id}, location={self.location})"
        )

#For now hard coded the hospital nodes so it will be easier to build the whole system
def creating_hospitals(G):
    hospital_nodes = [ox.distance.nearest_nodes(G, Y=52.1685456, X=22.2859858), ox.distance.nearest_nodes(G, Y=52.1782231, X=22.2919255)]
    hospitals = []
    for i in range(len(hospital_nodes)):
        hospital = Hospitals(hospital_id=i+1, hospital_node=hospital_nodes[i])
        hospitals.append(hospital)
    return hospitals