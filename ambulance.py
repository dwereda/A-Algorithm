from hospitals import creating_hospitals

class Ambulance:

    def __init__(self, ambulance_id, hospital_node, hospital_id):
        self.id = ambulance_id
        self.location = hospital_node
        self.status = "available"
        self.current_emergency = None
        self.hospital_id = hospital_id

    def __repr__(self):
        return (
            f"Ambulance(id={self.id}, location={self.location!r}, " 
            f"status={self.status!r}, current_emergency={self.current_emergency!r}, hospita_id={self.hospital_id})"
        )

def creating_ambulances(hospitals, number=12):
    ambulances = []

    for i in range(number):
        hospital = hospitals[i % len(hospitals)]
        ambulance = Ambulance(ambulance_id=i+1, hospital_node=hospital.location, hospital_id=hospital.id)
        ambulances.append(ambulance)
    return ambulances

