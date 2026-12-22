try:
    with open("sample.txt", "r") as file:
        lines = file.readlines()
    print("Total lines =", len(lines))
except FileNotFoundError:
    print("File not found. Run program19.py first.")