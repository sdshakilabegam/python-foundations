def find_largest(numbers):
    largest = numbers[0]
    for n in numbers:
        if n > largest:
            largest = n
    return largest

numbers = [12, 45, 7, 89, 23]

print("Numbers:", numbers)
print("Largest =", find_largest(numbers))