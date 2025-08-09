import json
from copy import deepcopy

# Base identifiers
ids = ["Michael", "Capt. Bizzy", "Lt. Randy", "Crenchlowe"]

# Define the structure types
structure_template = {
    "HQ": 1,
    "Armory": 1
    # Add more structurs here as needed
}

# Create a dict with each base starting at lvl. 1 for each structure
base_data = {base_id: deepcopy(structure_template) for base_id in ids}

# Save to JSON file

file_path = r"C:\Software\Python\boom_beach\Boom_Beach_Stats.json"

with open(file_path, "w") as f:
    json.dump(base_data, f, indent=2)