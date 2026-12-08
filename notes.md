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
