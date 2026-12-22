import json

student = {"name": "Shakila Begam", "company": "Sree Kavinya Technologies", "role": "Python Intern", "week": 9}

with open("student.json", "w") as file:
    json.dump(student, file, indent=4)

print("Saved to student.json")