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
            raise ValueError(f"Record with ID {id} does not exist.")
        return records[id]

    def add_park(self, name, location):
        park = Park(self.next_id(self.parks), name, location)
        self.parks[park.id] = park
        return park

    def add_mammal(self, name, species, diet):
        mammal = Mammal(self.next_id(self.animals), name, species, diet)
        self.animals[mammal.id] = mammal
        return mammal

    def add_bird(self, name, species, can_fly):
        bird = Bird(self.next_id(self.animals), name, species, can_fly)
        self.animals[bird.id] = bird
        return bird

    def add_spotter(self, name):
        spotter = Spotter(self.next_id(self.spotters), name)
        self.spotters[spotter.id] = spotter
        return spotter
    
    