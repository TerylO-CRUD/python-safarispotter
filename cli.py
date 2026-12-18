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

ACTIONS = {
    "1": add_park,
    "2": add_animal,
    "3": add_spotter,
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

            