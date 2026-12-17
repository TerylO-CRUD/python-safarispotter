from models.validators import require_text

class Park:
    def __init__(self, id, name, location):
        self.id = id
        self.name = name
        self.location = location

    @property
    def name(self):
        return self._name

    @name.setter
    def name(self, value):
        self._name = require_text(value, "Park name")

    def describe(self):
        return f"[{self.id}] {self.name}, {self.location}"

    def to_dict(self):
        return {"id": self.id, "name": self.name, "location": self.location}
    