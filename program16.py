student = {"name": "Shakila Begam", "college": "SRM Institute of Science and Technology", "role": "Intern"}
print("Record:", student)

student["company"] = "Sree Kavinya Technologies"
student["role"] = "Python Intern"
student["batch"] = "2026"
del student["batch"]

print("Updated record:")
for key in student:
    print(key, ":", student[key])