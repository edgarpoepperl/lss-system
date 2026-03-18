import os
import json

BASE = "."
OUTPUT = "devmemory/project_structure.json"

structure = {}

for root, dirs, files in os.walk(BASE):

    if "venv" in root:
        continue

    if "__pycache__" in root:
        continue

    structure[root] = files

with open(OUTPUT, "w") as f:
    json.dump(structure, f, indent=2)

print("Projektstruktur gespeichert:", OUTPUT)