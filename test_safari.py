from safari_manager import SafariManager
from storage import load, save

manager = SafariManager()
mara = manager.add_park("Maasai Mara", "Narok")
lion = manager.add_mammal("Lion", "Panthera leo", "meat")
fibo = manager.add_spotter("Fibo")
manager.log_sighting(fibo.id, lion.id, mara.id, "3", "2026-12-15")

save(manager, "test_data.json")
loaded = load("test_data.json")

assert loaded.animals[1].describe() == "[1] Lion (Panthera leo) - Mammal, eats meat"
assert loaded.parks[1].animals == [loaded.animals[1]]
assert loaded.animals[1].parks == [loaded.parks[1]]       
assert loaded.spotters[1].sightings[0].count == 3         
assert loaded.sightings[1].spotter is loaded.spotters[1]

for bad_count, bad_date in [("-2", "2026-12-15"), ("2", "2026-13-40"), ("2", "15/12/2026")]:
    try:
        manager.log_sighting(fibo.id, lion.id, mara.id, bad_count, bad_date)
        assert False, "bad data was accepted"
    except ValueError:
        pass
assert len(fibo.sightings) == 1

loaded.delete_sighting(1)
assert loaded.spotters[1].sightings == []
print("All checks passed.")

