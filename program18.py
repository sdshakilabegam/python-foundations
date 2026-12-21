sentence = input("Enter a sentence: ")
words = sentence.split()
print("Total words =", len(words))

counts = {}
for word in words:
    word = word.lower()
    if word in counts:
        counts[word] = counts[word] + 1
    else:
        counts[word] = 1

print("Word count:", counts)