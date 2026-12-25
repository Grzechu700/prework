import json
from pathlib import Path

def load_invoices(folder: Path) -> tuple[list[dict], list[str]]:
    invoices: list[dict] = []
    broken: list[str] = []
    for path in sorted(folder.glob("*.json")):
        try:
            with path.open(encoding="utf-8") as file:
                invoices.append(json.load(file))
        except json.JSONDecodeError:
            broken.append(path.name)
    return invoices, broken

invoices, broken = load_invoices(Path("data"))
print(f"Wczytano {len(invoices)} faktur, pominięto: {broken}")

# Before Python 3.9 i would use typing for type hints, for example:
# from typing import List, Tuple, Dict, Any
# def load_invoices(folder: Path) -> Tuple[List[Dict[str, Any]], List[str]]: