import json
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent

TYPE_CHART_PATH = PROJECT_ROOT / "Lua" / "data" / "type_chart.json"

with TYPE_CHART_PATH.open("r", encoding="utf-8") as file:
    typeChart =json.load(file)

print(typeChart["Fire"].get("Fairy", 1))