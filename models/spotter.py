from models.validartors import require_text

class Spotter:
    def __init__(self, id, name):
        self.id = id
        self.name = name
        self.sight
        self._sightings = []

    @property
    def name(self):
        return self._name

    @name.setter
    def name(self, value):
        self._name = require_text(value, "Spotter name")
    @property
    def sightings(self):
        return list(self._sightings)

    def add_sighting(self, sighting):
        self._sightings.append(sighting)

    def remove_sighting(self, sighting):
        self._sightings.remove(sighting)

    def describe(self):
        return f"[{self.id}] {self.name} - {len(self._sightings)} sighting(s)"

    def to_dict(self):
        return {"id": self.id, "name": self.name}
    