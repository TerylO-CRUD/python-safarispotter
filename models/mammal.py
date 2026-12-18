from models.animal import Animal

class Mammal(Animal):

    def __init__(self, id, name, species, diet):
        super().__init__(id, name, species)
        self.diet = diet

    def describe(self):
        return f"{super().describe()} - Mammal, eats {self.diet}"

    def to_dict(self):
        data = super().to_dict()
        data["type"] = "Mammal"
        data["diet"] = self.diet
        return data
        