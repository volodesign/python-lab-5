import json
from pathlib import Path

in_path = Path("people.json")

if not in_path.exists():
    print("Немає файлу people.json")
else:
    with in_path.open("r", encoding="utf-8") as f:
        data = json.load(f)

    print("Записи з файлу people.json:")
    for surname, value in data.items():
        name, patronymic, year = value
        print(f"{surname}: {name} {patronymic}, р.н. {year}")
