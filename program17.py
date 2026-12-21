marks = {"Maths": 85, "Science": 90, "English": 78, "History": 88}

total = 0
for subject in marks:
    print(subject, ":", marks[subject])
    total = total + marks[subject]

average = total / len(marks)
print("Total =", total)
print("Average =", average)