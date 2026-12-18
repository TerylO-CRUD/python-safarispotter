import json

from models.bird import Bird
from models.mammal import Mammal
from models.park import Park
from models.sighting import Sighting
from models.spotter import Spotter
from safari_manager import SafariManager

DATA_FILE = "safari_data.json"

def save(manager, path=DATA_FILE):
    data = {
        "animals": [animal.to_dict() for animal in manager.animals.values()],
        "parks": [park.to_dict() for park in manager.parks.values()],
        "spotters": [spotter.to_dict() for spotter in manager.spotters.values()],
        "sightings": [sighting.to_dict() for sighting in manager.sightings.values()],
    }
    with open(path, "w") as file:
        json.dump(data, file, indent=2)

def load(path=DATA_FILE):
    manager = SafariManager()
    try:
        with open(path) as file:
            data = json.load(file)
    except FileNotFoundError:
        return manager

    for item in data.get("animals", []):
        if item["type"] == "Mammal":
            animal = Mammal(item["id"], item["name"], item["species"], item["diet"])
        else:
            animal = Bird(item["id"], item["name"], item["species"], item["can_fly"])
        manager.animals[animal.id] = animal

    for item in data.get("parks", []):
        park = Park(item["id"], item["name"], item["location"])
        manager.parks[park.id] = park
    for animal_id in item["animal_ids"]:
        park.add_animal(manager.animals[animal_id])

    for item in data.get("spotters", []):
        spotter = Spotter(item["id"], item["name"])
        manager.spotters[spotter.id] = spotter

    for item in data.get("sightings", []):
        sighting = Sighting(
            item["id"],
            manager.spotters[item["spotter_id"]],
            manager.animals[item["animal_id"]],
            manager.parks[item["park_id"]],
            item["count"],
            item["date"],        
            )
        manager.sightings[sighting.id] = sighting
    return manager