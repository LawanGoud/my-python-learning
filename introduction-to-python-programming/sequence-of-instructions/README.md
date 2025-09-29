# 🐍 Python Learning Notes

## Sequence of Instructions

### Program

- A **program** is a sequence of instructions given to a computer.

---

### Defining a Variable

- A variable gets created when you assign a value to it for the first time.

**Example:**

```python
age = 10
```

---

### Printing Value in a Variable

```python
age = 10
print(age)
```

**Output:**

```
10
```

```python
age = 10
print("age")
```

**Output:**

```
age
```

⚡ Note:

- If variable name is enclosed in quotes → prints the text `"age"`.
- Without quotes → prints the **value** stored in the variable.

---

### Order of Instructions

- Python executes code **line by line**.

**Example:**

```python
print(age)
age = 10
```

**Output:**

```
NameError: name 'age' is not defined
```

- Error occurs because the variable `age` was not yet created when we tried to print it.

---

### Spacing in Python

- Having spaces at the beginning of a line (unexpected indent) causes errors.

**Example (error):**

```python
a = 10 * 5
b = 5 * 0.5
 b = a + b
```

**Output:**

```
IndentationError: unexpected indent
```

✅ Correct code:

```python
a = 10 * 5
b = 5 * 0.5
b = a + b
```

---

### Variable Assignment

- Values in variables can be **changed** (re-assigned).

**Example:**

```python
a = 1
print(a)
a = 2
print(a)
```

**Output:**

```
1
2
```

---

### Examples of Variable Assignment

```python
a = 2
print(a)
a = a + 1
print(a)
```

**Output:**

```
2
3
```

```python
a = 1
b = 2
a = b + 1
print(a)
print(b)
```

**Output:**

```
3
2
```

---

### Expression

- An **expression** is a valid combination of values, variables, and operators.

**Examples:**

- `a * b`
- `a + 2`
- `5 * 2 + 3 * 4`

---

### BODMAS (Order of Operations)

- Standard order of evaluating an expression:

  - **B**rackets
  - **O**rders (powers, square roots, etc.)
  - **D**ivision
  - **M**ultiplication
  - **A**ddition
  - **S**ubtraction

**Example:**

```python
print(10 / 2 + 3)
print(10 / (2 + 3))
```

**Output:**

```
8.0
2.0
```

---

Write a small program (static variables) that:

- Stores `x = 8`, `y = 3`
- Prints `x`, `y`
- Prints `x + y`, `x - y`, `x * y`, `x / y`
- Increments `x` by 5 and prints new `x`

Solution:

```python
x = 8
y = 3

print("x =", x)
print("y =", y)

print("x + y =", x + y)
print("x - y =", x - y)
print("x * y =", x * y)
print("x / y =", x / y)

x = x + 5
print("x after increment =", x)
```

Expected output:

```
x = 8
y = 3
x + y = 11
x - y = 5
x * y = 24
x / y = 2.6666666666666665
x after increment = 13
```

(If you prefer cleaner division result, we’ll cover formatting later.)

---

### Optional: Input version (if you want to try `input()` and casting)

```python
# Try only if you've seen input() and type conversion
x = int(input("Enter x: "))
y = int(input("Enter y: "))

print("x + y =", x + y)
```

This requires converting strings from `input()` to `int()`.

---

# Quick Debugging Tips

- Read the traceback message — it tells the error type and line number.
- `NameError` → variable used before definition.
- `IndentationError` → stray spaces or wrong block indentation.
- `TypeError` or `ValueError` may appear later when types mismatch (we’ll practice casting soon).

---

# Tracker Update & Next Steps

### ✅ Completed (updated)

- Sequence of Instructions
- Defining variables & assignment
- Printing variable vs string
- Order of execution (line-by-line)
- Spacing / Indentation basics
- Expressions & BODMAS

### 🔜 Next I recommend

- **Type checking**: `type()` examples
- **Type conversion (casting)**: `int()`, `float()`, `str()`
- **User input** with `input()` + casting
- **More operators**: `//` (floor division), `%` (modulo), `**` (power)
- **String formatting** and f-strings
