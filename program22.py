import json

try:
    with open("student.json", "r") as file:
        data = json.load(file)
    print("Loaded data:", data)
    print("Name:", data["name"])
    print("Role:", data["role"])
except FileNotFoundError:
    print("File not found. Run program21.py first.")