# Python Notes - Day 1 (Monday, 7 December 2026)

## 1. What is Python?

Python is a simple programming language used for AI, web development and automation.

## 2. Setup

- Check the version: `python3 --version` (installed: Python 3.14.7)
- Editor used: VS Code

## 3. How to run a program

Save the file as `name.py`, then run it in the terminal:
`python3 name.py`

## 4. print()

Shows output on the screen.
`print("Hello")`

## 5. Variables

A variable is a name that stores a value.
`a = 10`

## 6. Data types

| Type  | Meaning        | Example   |
| ----- | -------------- | --------- |
| int   | whole number   | 10        |
| float | decimal number | 98.6      |
| str   | text           | "Shakila" |
| bool  | True or False  | True      |

## 7. Comments

A line starting with `#` is ignored by Python.

## 8. Programs written today

1. program1.py - prints name and college
2. program2.py - adds two numbers (output: Sum = 30)
3. program3.py - converts Celsius to Fahrenheit (formula: F = C x 9/5 + 32, output: 37 C = 98.6 F)

---

# Python Notes - Day 2 (Tuesday, 8 December 2026)

Topic: input(), arithmetic operators, if / elif / else

## 1. input()

- `input()` asks the user to type something while the program is running.
- The text inside the brackets is the message shown to the user.
- `input()` always gives the value as text (str), even if the user types a number.

```python
name = input("Enter your name: ")
print("Hello", name)
```

## 2. int()

- `int()` converts text into a whole number so we can do maths with it.
- Without `int()`, typing 5 and 3 and adding them would give `53`, because text is joined together.

```python
num = int(input("Enter a number: "))
```

## 3. Arithmetic operators

| Operator | Meaning                | Example | Result |
| -------- | ---------------------- | ------- | ------ |
| +        | add                    | 7 + 8   | 15     |
| -        | subtract               | 7 - 8   | -1     |
| \*       | multiply               | 4 \* 3  | 12     |
| /        | divide (gives a float) | 10 / 4  | 2.5    |
| %        | remainder              | 10 % 3  | 1      |

- `%` is used to check even or odd. If `num % 2` is 0, the number is even.

## 4. Comparison operators

| Operator | Meaning                  |
| -------- | ------------------------ |
| ==       | equal to                 |
| !=       | not equal to             |
| >        | greater than             |
| <        | less than                |
| >=       | greater than or equal to |
| <=       | less than or equal to    |

- `=` stores a value in a variable. `==` compares two values. They are different.
- A comparison gives `True` or `False`.

## 5. if / elif / else

- It lets the program choose what to do.
- `if` runs when its condition is True.
- `elif` is checked only when the earlier conditions were False. There can be many `elif` parts.
- `else` runs when none of the conditions above were True.
- Only one block runs.

```python
num = 5
if num > 0:
    print("Positive")
elif num < 0:
    print("Negative")
else:
    print("Zero")
```

## 6. Rules for if / elif / else

- Every `if`, `elif` and `else` line ends with a colon `:`.
- The lines inside each block are indented by 4 spaces.
- Python uses the indentation to know which lines belong to which block.
- `else` has no condition.

## 7. Program 4 - Even or odd

```python
num = int(input("Enter a number: "))

if num % 2 == 0:
    print(num, "is even")
else:
    print(num, "is odd")
```

- The number is read with `input()` and converted with `int()`.
- `num % 2` gives the remainder after dividing by 2.
- Remainder 0 means even. Any other remainder means odd.

Sample run:

```
Enter a number: 27
27 is odd
```

## 8. Program 5 - Largest of two numbers

```python
a = int(input("Enter first number: "))
b = int(input("Enter second number: "))

if a > b:
    print(a, "is larger")
elif b > a:
    print(b, "is larger")
else:
    print("Both numbers are equal")
```

- If `a` is greater, `a` is printed. Otherwise `b` is checked.
- If neither is greater, the numbers must be equal, so `else` runs.

Sample run:

```
Enter first number: 274
Enter second number: 708
708 is larger
```

## 9. Program 6 - Simple calculator (add and subtract)

```python
a = int(input("Enter first number: "))
b = int(input("Enter second number: "))
op = input("Enter operation (+ or -): ")

if op == "+":
    print("Result =", a + b)
elif op == "-":
    print("Result =", a - b)
else:
    print("Invalid operation")
```

- `op` is read with `input()` only, with no `int()`, because it is text.
- `==` compares what the user typed with "+" or "-".
- Any other symbol runs `else` and prints "Invalid operation".

Sample runs:

```
Enter first number: 7
Enter second number: 8
Enter operation (+ or -): +
Result = 15
```

```
Enter first number: 7
Enter second number: 8
Enter operation (+ or -): -
Result = -1
```

```
Enter first number: 7
Enter second number: 8
Enter operation (+ or -): =
Invalid operation
```

## 10. Common errors

| Error            | Cause                                                   | Fix                                                 |
| ---------------- | ------------------------------------------------------- | --------------------------------------------------- |
| ValueError       | `int()` was given text that is not a number, like "abc" | Type only digits when the program asks for a number |
| IndentationError | The lines inside `if` or `else` are not indented        | Indent the lines by 4 spaces                        |
| SyntaxError      | A colon `:` is missing after `if`, `elif` or `else`     | Add the colon at the end of the line                |
| TypeError        | Text and a number were mixed, like `"5" + 3`            | Convert the text with `int()`                       |

## 11. Summary of today

- Took user input with `input()`.
- Converted text to numbers with `int()`.
- Used `%` and the comparison operators.
- Made decisions with `if / elif / else`.
- Wrote and tested 3 programs: even or odd, largest of two numbers, simple calculator.
- GitHub commit ID: 1190961

---

# Python Notes - Day 3 (Wednesday, 9 December 2026)

Topic: loops - for, while and range

## 1. What is a loop?

- A loop repeats a block of code many times, so we do not write the same line again and again.
- Python has two main loops: `for` and `while`.

## 2. range()

- `range()` gives a series of numbers.
- `range(1, 11)` gives 1, 2, 3, ... 10.
- The start number is included. The end number is **not** included.
- `range(5)` starts from 0 and gives 0, 1, 2, 3, 4.

## 3. for loop

- Repeats the code once for each number in a range.
- The variable (like `i`) takes the next number each time.

```python
for i in range(1, 4):
    print(i)
```

Output:

```
1
2
3
```

## 4. while loop

- Repeats the code as long as its condition is True.
- The variable used in the condition must change inside the loop, or the loop never stops.

```python
i = 1
while i <= 3:
    print(i)
    i = i + 1
```

## 5. for vs while

| for loop                                   | while loop                                          |
| ------------------------------------------ | --------------------------------------------------- |
| Used when we know how many times to repeat | Used when we repeat until a condition becomes False |
| Gets its numbers from range()              | Needs a variable that we update ourselves           |

## 6. Rules

- The `for` and `while` lines end with a colon `:`
- The lines inside the loop are indented by 4 spaces.
- The loop stops when the range ends, or when the while condition becomes False.

## 7. Program 7 - Print 1 to 10

```python
for i in range(1, 11):
    print(i)
```

- `range(1, 11)` gives the numbers 1 to 10, and `print(i)` shows each one.

Output: the numbers 1 to 10, one per line.

## 8. Program 8 - Multiplication table of a number

```python
num = int(input("Enter a number: "))

for i in range(1, 11):
    print(num, "x", i, "=", num * i)
```

- The number is read with `input()` and `int()`.
- The loop runs for i = 1 to 10 and prints `num x i = result`.

Sample run (input 5):

```
5 x 1 = 5
5 x 2 = 10
...
5 x 10 = 50
```

## 9. Program 9 - Sum of 1 to 10

```python
total = 0
i = 1

while i <= 10:
    total = total + i
    i = i + 1

print("Sum of 1 to 10 =", total)
```

- `total` starts at 0 and keeps the running sum.
- Each time, `i` is added to `total`, and then `i` goes up by 1.
- When `i` becomes 11, the condition is False and the loop stops.

Output: `Sum of 1 to 10 = 55`

## 10. Common errors and mistakes

| Problem                         | Cause                                         | Fix                                                |
| ------------------------------- | --------------------------------------------- | -------------------------------------------------- |
| Infinite loop                   | The variable in a while loop is never updated | Update it inside the loop. Press Ctrl + C to stop. |
| Output stops at 9 instead of 10 | The end number of range() is not included     | Use `range(1, 11)`                                 |
| IndentationError                | Lines inside the loop are not indented        | Indent by 4 spaces                                 |
| SyntaxError                     | Colon missing after `for` or `while`          | Add the colon                                      |

## 11. Summary of today

- Learned `range()`, the `for` loop and the `while` loop.
- Wrote and tested 3 programs: print 1 to 10, multiplication table, sum of 1 to 10.
- Learned how to stop an infinite loop with Ctrl + C.

---

# Python Notes - Day 4 (Thursday, 10 December 2026)

Topic: lists - create, add, remove, loop through a list

## 1. What is a list?

- A list stores many values in one variable.
- It is written inside square brackets, with items separated by commas.
- A list can hold numbers, text, or both.

```python
marks = [78, 85, 90, 67, 88]
fruits = ["apple", "banana", "mango"]
```

## 2. Index

- Every item has a position called an index.
- The index starts at **0**, not 1.
- `fruits[0]` is "apple", `fruits[1]` is "banana", and `fruits[2]` is "mango".

## 3. List operations

| Operation    | Code                           | What it does              |
| ------------ | ------------------------------ | ------------------------- |
| Create       | `fruits = ["apple", "banana"]` | Makes a list              |
| Add          | `fruits.append("orange")`      | Adds an item at the end   |
| Remove       | `fruits.remove("banana")`      | Removes that item         |
| Get one item | `fruits[0]`                    | Gives the first item      |
| Count items  | `len(fruits)`                  | Gives the number of items |

## 4. Looping through a list

- A `for` loop takes each item of the list one by one.

```python
for f in fruits:
    print(f)
```

## 5. Practice file - lists_practice.py

```python
fruits = ["apple", "banana", "mango"]
print(fruits)

fruits.append("orange")
print(fruits)

fruits.remove("banana")
print(fruits)

print(fruits[0])
print(len(fruits))

for f in fruits:
    print(f)
```

Output:

```
['apple', 'banana', 'mango']
['apple', 'banana', 'mango', 'orange']
['apple', 'mango', 'orange']
apple
3
apple
mango
orange
```

## 6. Program 10 - Total and average of 5 marks

```python
marks = [78, 85, 90, 67, 88]

total = 0
for m in marks:
    total = total + m

average = total / len(marks)

print("Marks:", marks)
print("Total =", total)
print("Average =", average)
```

- `total` starts at 0 and each mark is added to it inside the loop.
- Average = total / number of marks = 408 / 5 = 81.6.
- `len(marks)` gives the number of marks, so the program works for any list size.

Output:

```
Marks: [78, 85, 90, 67, 88]
Total = 408
Average = 81.6
```

## 7. Program 11 - Largest number in a list

```python
numbers = [12, 45, 7, 89, 23]

largest = numbers[0]
for n in numbers:
    if n > largest:
        largest = n

print("Numbers:", numbers)
print("Largest =", largest)
```

- `largest` starts as the first number in the list.
- The loop checks every number. If a number is bigger than `largest`, it becomes the new `largest`.
- Steps: 12, then 45 is bigger, then 7 is not, then 89 is bigger, then 23 is not. Final answer: 89.

Output:

```
Numbers: [12, 45, 7, 89, 23]
Largest = 89
```

## 8. Shortcuts (for knowledge)

- `sum(marks)` gives the total of a list of numbers.
- `max(numbers)` gives the largest number.
- We used loops today to understand how they work.

## 9. Common errors

| Error         | Cause                                                              | Fix                                      |
| ------------- | ------------------------------------------------------------------ | ---------------------------------------- |
| IndexError    | Used an index that does not exist, like `fruits[5]` in a list of 3 | Use an index from 0 to len - 1           |
| ValueError    | `remove()` was given an item that is not in the list               | Check that the item is in the list first |
| SyntaxError   | A bracket or comma is missing in the list                          | Check the brackets and commas            |
| Wrong average | Divided by a fixed number instead of `len()`                       | Use `total / len(marks)`                 |

## 10. Summary of today

- Learned to create a list, add and remove items, and loop through a list.
- Learned that the index starts from 0.
- Wrote and tested 2 programs: total and average of marks, largest number in a list.
- Made a practice file for list basics.

## Day 5 - Revision and Functions (Fri 11 Dec 2026)

### Function

- A function is a named block of code that we write once and use many times.
- Defined with `def`, followed by the name, brackets and a colon.
- The code inside is indented by 4 spaces.
- The function runs only when we call it by its name.

### Parameters and return

- Parameters are the values we pass into the brackets, like `name` or `marks`.
- `return` sends a result back to the place where the function was called.
- `print` only shows a value on the screen. `return` gives the value back so it can be stored in a variable.

### Examples

def greet(name):
print("Hello,", name)

def add(a, b):
return a + b

result = add(5, 3) # result is 8

### Programs rewritten with functions

- program12.py: Program 10 (average of marks) using calculate_average(marks).
- program13.py: Program 11 (largest number) using find_largest(numbers).
- Output is the same as before. The code is now reusable.

### Common errors

- NameError: the function is called before it is defined.
- IndentationError: the lines inside the function are not indented.
- Function returns None: `return` is missing.
- TypeError: wrong number of arguments given when calling.

### Week 7 revision

- Mon: print, variables, data types
- Tue: input, operators, if/elif/else
- Wed: loops (for, while, range)
- Thu: lists
- Fri: functions

### Summary

- Learned def, parameters and return.
- Rewrote 2 programs using functions.
- Created the README for the week.

## Week 9 - Day 1 - Strings and Dictionaries (Mon 21 Dec 2026)

### Strings

- A string is text inside quotes. Each character has an index starting from 0.
- Slicing: word[0:3] gives characters 0 to 2 (end index not included).
- word[-1] gives the last character. word[::-1] reverses the string.
- Methods: upper(), lower(), capitalize(), strip(), replace(), split(), len()

### Dictionaries

- A dictionary stores data as key : value pairs inside curly brackets { }.
- Access: student["name"]
- Add or update: student["year"] = 2 (adds if the key is new, updates if it exists)
- Delete: del student["year"]
- Loop: for key in student: print(key, student[key])
- get() gives a default value if the key is missing, so there is no KeyError.

### Programs

- program14.py: reverse a word using slicing [::-1]
- program15.py: count vowels using a loop and "in"
- program16.py: student record dictionary (add, update, delete, loop)
- program17.py: marks dictionary with total and average
- program18.py: word count of a sentence using split() and a dictionary

### Common errors

- KeyError: the key does not exist in the dictionary (use get() or check first).
- IndexError: string index out of range.
- TypeError: strings cannot be changed by index, e.g. word[0] = "a".
- Word count wrong: forgot lower(), so "The" and "the" count separately.

### Summary

- Learned string methods, slicing and dictionaries.
- Wrote 2 practice files and 5 programs.

## Week 9 - Day 2 - Files and JSON (Tue 22 Dec 2026)

### Text files

- open("name", "w") writes (creates the file, or erases an old one).
- open("name", "r") reads. open("name", "a") appends to the end.
- Best practice: with open(...) as file: it closes the file automatically.
- file.write(text) writes. Use \n for a new line.
- file.read() gives all the text. file.readlines() gives a list of lines.

### JSON

- JSON is a text format to store data. It looks like a Python dictionary.
- import json is needed first.
- json.dump(data, file) saves a dictionary to a file. indent=4 makes it neat.
- json.load(file) reads the file back as a dictionary.

### try / except

- The code in try runs normally. If an error happens, the except block runs instead of crashing.
- FileNotFoundError: the file does not exist.
- ValueError: wrong type of value, like int("abc").
- ZeroDivisionError: dividing by zero.

### Programs

- program19.py: write a text file and read it back
- program20.py: count lines in the file
- program21.py: save a dictionary to student.json
- program22.py: load the JSON file and print it

### Common errors

- FileNotFoundError: reading before the file is created (run program19 first).
- Forgot "w" mode, so nothing was written.
- Used json.load on a file opened in "w" mode (io.UnsupportedOperation).
- JSONDecodeError: the JSON file is empty or has wrong syntax.

### Summary

- Learned to read and write text files, and to save and load JSON.
- Used try/except to handle errors.
- Wrote 1 practice file and 4 programs.

## Week 9 - Day 3 - Mini Project: Contact Book (Wed 23 Dec 2026)

### Project

- A menu-driven Contact Book that adds, views, searches and deletes contacts.
- Contacts are stored in contacts.json using json.dump and json.load.
- Files: contact_book/contact_book.py and contact_book/README.md

### Design

- Contacts are stored in a dictionary: name -> {"phone": ..., "email": ...}
- Each feature is a separate function, so the code is easy to read and fix.
- The menu runs inside a while True loop and stops with break when the user chooses 5.

### Functions

- load_contacts(): reads the JSON file. Returns an empty dictionary if the file is missing or empty.
- save_contacts(contacts): writes the dictionary to the JSON file.
- find_name(contacts, name): finds a name ignoring capital and small letters.
- add_contact(): asks for name, phone, email. Stops duplicates and empty names.
- view_contacts(): prints all contacts with numbers.
- search_contact(): partial match using "in" and lower().
- delete_contact(): removes a contact with del and saves.
- main(): shows the menu and calls the functions.

### Concepts used

- Functions with parameters and return, dictionaries, loops, strings, JSON files, try/except.

### Common errors

- FileNotFoundError / JSONDecodeError: handled in load_contacts with try/except.
- Contacts lost after exit: forgot to call save_contacts after adding or deleting.
- KeyError: used a name that is not in the dictionary (find_name checks first).
- Running the program from the wrong folder creates contacts.json in the wrong place.

### Summary

- Built a complete mini project using functions and JSON.
- Wrote a README with setup steps and sample output.

## Week 9 - Day 4 - Virtual Environment and Public API (Thu 24 Dec 2026)

- Virtual environment: a private Python space for one project (python3 -m venv venv, source venv/bin/activate)
- pip: installs packages (pip install requests, pip list, pip freeze > requirements.txt)
- requests: library to call an API (requests.get(url))
- API: a way for programs to talk to each other. JSON data is returned.
- response.status_code: 200 means OK, 404 means not found
- response.json(): converts the JSON reply into a Python dictionary
- raise_for_status(): raises an error if the status is 4xx or 5xx
- timeout=10: stops waiting after 10 seconds
- Errors handled: ConnectionError, Timeout, HTTPError, RequestException
- Nested data: data["address"]["city"]
- Summary: called one free public API, printed selected fields and handled errors with try/except. Commit ID: **\_\_**

## Week 9 - Day 4 - FastAPI Introduction (Thu 24 Dec 2026)

- API: a way for programs to talk to each other. FastAPI is a Python framework to build APIs.
- Uvicorn: the server that runs the FastAPI app (uvicorn main:app --reload)
- app = FastAPI() creates the app
- @app.get("/contacts") is a decorator. It links a URL to the function below it.
- Path parameter: /contacts/{name} takes the name from the URL
- HTTPException(status_code=404, detail=...) returns an error to the client
- Swagger docs: automatic page at /docs to test the endpoints
- Endpoints: GET /contacts (all contacts), GET /contacts/{name} (one contact)
- Summary: built a small API that returns the Contact Book data and tested it in Swagger. Commit ID: **\_\_**
