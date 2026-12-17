from models.animal import Animal

class Bird(Animal):

    def __init__(self, id, name, species, can_fly):
        super().__init__(id, name, species)
        self.can_fly = can_fly

    def describe(self):
        flies = "flies" if self.can_fly else "does not fly"
        return f"{super().describe()} - Bird, {flies}"

    def to_dict(self):
        data = super().to_dict()
        data["type"] = "Bird"
        data["can_fly"] = self.can_fly
        return data