from models.bird import Bird
from models.mammal import Mammal
from models.park import Park
from models.sighting import Sighting
from models.spotter import Spotter

class SafariManager:
    def __init__(self):
        self.animals = {}
        self.parks = {}
        self.spotters = {}
        self.sightings = {}

    def next_id(self, records):
        if not records:
            return 1
        return max(records.keys()) + 1

    def get(self, records, id):
        if id not in records:
            raise ValueError(f"Record with ID {id} does not exist."
        return records[id]
        )