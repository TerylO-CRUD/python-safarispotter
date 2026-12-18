from storage import save

MENU = """
===== Safari Spotter =====
1. Add park
2. Add animal
3. Register spotter
4. Link animal to park
5. Log sighting
6. View everything
7. View a spotter's sightings
8. View parks for an animal
9. Update a sighting
10. Delete a sighting
0. Exit
"""


def ask(prompt):
    return input(prompt).strip()


def ask_int(prompt):
    """Keep asking until the user types a number."""
    while True:
        value = ask(prompt)
        if value.isdigit():
            return int(value)
        print("Please enter a number.")


def show(items):
    if not items:
        print("Nothing here yet.")
    for item in items:
        print(" ", item.describe())

def add_park(manager):
    park = manager.add_park(ask("Park name: "), ask("Location: "))
    print("Added", park.describe())

def add_animal(manager):
    kind = ask("Type (1 = Mammal, 2 = Bird): ")
    if kind not in ("1", "2"):
        print("Invalid type.")
        return
    name = ask("Name: ")
    species = ask("Species: ")
    if kind == "1":
        animal = manager.add_mammal(name, species, ask("Diet: "))
    else:
        can_fly = ask("Can it fly? (y/n): ").lower() == "y"
        animal = manager.add_bird(name, species, can_fly)
    print("Added", animal.describe())


def add_spotter(manager):
    spotter = manager.add_spotter(ask("Your name: "))
    print("Registered", spotter.describe())

def link_animal(manager):
    manager.link_animal_to_park(ask_int("Animal ID: "), ask_int("Park ID: "))
    print("Linked.")


def log_sighting(manager):
    sighting = manager.log_sighting(
        spotter_id=ask_int("Spotter ID: "),
        animal_id=ask_int("Animal ID: "),
        park_id=ask_int("Park ID: "),
        count=ask("How many did you see? "),
        date=ask("Date (e.g. 2026-12-15): "),
    )
    print("Logged:", sighting.describe())

def view_all(manager):
    print("\nParks:")
    show(manager.parks.values())
    print("Animals:")
    show(manager.animals.values())
    print("Spotters:")
    show(manager.spotters.values())
    print("Sightings:")
    show(manager.sightings.values())


def view_spotter_sightings(manager):
    show(manager.sightings_for_spotter(ask_int("Spotter ID: ")))


def view_animal_parks(manager):
    show(manager.parks_for_animal(ask_int("Animal ID: ")))


def update_sighting(manager):
    sighting = manager.get(manager.sightings, ask_int("Sighting ID: "))
    new_count = ask(f"New count (Enter to keep {sighting.count}): ")
    if new_count:
        sighting.count = new_count
    new_date = ask(f"New date (Enter to keep {sighting.date}): ")
    if new_date:
        sighting.date = new_date
    print("Updated:", sighting.describe())

def delete_sighting(manager):
    manager.delete_sighting(ask_int("Sighting ID: "))
    print("Deleted.")

ACTIONS = {
    "1": add_park,
    "2": add_animal,
    "3": add_spotter,
    "4": link_animal,
    "5": log_sighting,
    "6": view_all,
    "7": view_spotter_sightings,
    "8": view_animal_parks,
    "9": update_sighting,
    "10": delete_sighting,
}


def run(manager):
    while True:
        print(MENU)
        choice = ask("Choose an option: ")
        if choice == "0":
            print("Kwaheri!")
            break
        action = ACTIONS.get(choice)
        if action is None:
            print("Invalid option.")
            continue
        try:
            action(manager)
            save(manager)  
            except ValueError as error:
            print("Error:", error)

            