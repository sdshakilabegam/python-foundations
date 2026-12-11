def calculate_average(marks):
    total = 0
    for m in marks:
        total = total + m
    return total / len(marks)

marks = [78, 85, 90, 67, 88]
average = calculate_average(marks)

print("Marks:", marks)
print("Average =", average)