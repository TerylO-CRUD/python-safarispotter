# Safari Spotter

A Python command-line app for logging wildlife sightings in Kenyan parks. Data is saved to `safari_data.json`.

## Features
- Add parks, animals (mammals and birds) and spotters
- Link animals to parks
- Log, view, update and delete sightings

## OOP concepts
- **Inheritance:** `Mammal` and `Bird` extend `Animal`
- **Encapsulation:** properties validate names, counts and dates
- **One-to-many:** a `Spotter` has many `Sighting`s
- **Many-to-many:** `Park` ↔ `Animal`
- **JSON:** objects are saved with `to_dict()`, and links are restored on load

## Setup and run
    git clone https://github.com/<your-username>/python-safarispotter.git
    cd python-safarispotter
    python3 main.py

Run the tests with `python3 test_safari.py`.
