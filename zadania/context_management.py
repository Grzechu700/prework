from pathlib import Path
from json import load


path = Path("zadania/context_management.py")
new_path = path / "test.txt"

with open(new_path, "r", encoding="utf-8") as file:
    data = load(file)