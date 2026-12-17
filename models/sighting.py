from models.validators import require_date


class Sighting:
    def __init__(self, id, spotter, animal, park, count, date):
        self.id = id
        self.spotter = spotter
        self.animal = animal
        self.park = park
        self.count = count
        self.date = date
        spotter.add_sighting(self)

    @property
    def count(self):
        return self._count

    @count.setter
    def count(self, value):
        if not str(value).isdigit() or int(value) < 1:
            raise ValueError("Count must be a whole number of at least 1.")
        self._count = int(value)

    @property
    def date(self):
        return self._date

    @date.setter
    def date(self, value):
        self._date = require_date(value)

    def describe(self):
        return (f"[{self.id}] {self.date}: {self.spotter.name} saw "
                f"{self.count} {self.animal.name} in {self.park.name}")

    def to_dict(self):
        return {"id": self.id, "spotter_id": self.spotter.id, "animal_id": self.animal.id,
                "park_id": self.park.id, "count": self.count, "date": self.date}

    