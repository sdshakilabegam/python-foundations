with open("sample.txt", "w") as file:
    file.write("Hello, this is my first file.\n")
    file.write("I am learning Python at Sree Kavinya Technologies.\n")
    file.write("Today I am learning files and JSON.\n")
print("File written successfully")

with open("sample.txt", "r") as file:
    content = file.read()
print("File content:")
print(content)