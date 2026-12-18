from models.validators import require_text

class Animal:

    def __init__(self, id, name, species):
        self.id = id
        self.name = name
        self.species = species
        self._parks = []

    @property
    def name(self):
        return self._name

    @name.setter
    def name(self, value):
        self._name = require_text(value, "Name")

    @property
    def parks(self):
        return list(self._parks)
    
    def add_park(self, park):
        if park not in self._parks:
            self._parks.append(park)

    def describe(self):
        return f"[{self.id}] {self.name} ({self.species})"

    def to_dict(self):
        return {"id": self.id, "name": self.name, "species": self.species}

