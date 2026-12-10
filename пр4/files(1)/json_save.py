import json

def json_save(data, filename="data.json"):
    """json (вбудована): зберігає дані у JSON-файл і читає назад."""
    with open(filename, "w", encoding="utf-8") as file:
        json.dump(data, file, ensure_ascii=False, indent=2)
    with open(filename, "r", encoding="utf-8") as file:
        return json.load(file)
