# 🐍 Sequence of Instructions Hands-On

## 1️⃣ Defining and Printing Variables

# Define a variable
age = 10

# Print the value of the variable
print(age)        # Output: 10

# Print the variable name as text
print("age")      # Output: age

# ❌ Common mistakes (uncomment one by one to see errors)
# print(AGE)        # NameError: variable not defined
# print(age         # SyntaxError: missing closing parenthesis



## 2️⃣ Order of Instructions

# Python executes line by line
# Uncomment the next two lines to see NameError
# print(height)
# height = 5.9

# Correct order
height = 5.9
print(height)      # Output: 5.9



## 3️⃣ Spacing / Indentation

# ❌ Incorrect indentation example (will cause error)
# a = 10
#  b = 20        # IndentationError

# Correct indentation
a = 10
b = 20
c = a + b
print(c)           # Output: 30


## 4️⃣ Variable Assignment & Reassignment

# Assign value to a
a = 1
print(a)          # Output: 1

# Reassign value to a
a = 2
print(a)          # Output: 2

# Increment a by 1
a = a + 1
print(a)          # Output: 3

# Multiple variables example
x = 5
y = 3
x = y + 1
print(x)          # Output: 4
print(y)          # Output: 3


## 5️⃣ Expressions

# Simple expressions
a = 2
b = 3

print(a * b)      # Output: 6
print(a + 2)      # Output: 4
print(5 * 2 + 3 * 4)  # Output: 22

# Using BODMAS
print(10 / 2 + 3)      # Output: 8.0
print(10 / (2 + 3))    # Output: 2.0
