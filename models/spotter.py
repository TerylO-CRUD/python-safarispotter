from models.validartors import require_text

class Spotter:
    def __init__(self, id, name):
        self.id = id
        self.name = name

    @property
    def name(self):
        return self._name

    @name.setter
    def name(self, value):
        self._name = require_text(value, "Spotter name")

    def describe(self):
        return f"[{self.id}] {self.name}"

    def to_dict(self):
        return {"id": self.id, "name": self.name}
    