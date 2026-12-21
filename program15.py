text = input("Enter a word or sentence: ")
count = 0
for ch in text.lower():
    if ch in "aeiou":
        count = count + 1
print("Vowels =", count)