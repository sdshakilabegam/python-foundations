student = {"name": "Shakila", "college": "SRM"}
print(student["name"])

student["year"] = 2
student["college"] = "SRM Institute"
print(student)

del student["year"]
print(student)

for key in student:
    print(key, ":", student[key])

print(student.get("phone", "Not available"))