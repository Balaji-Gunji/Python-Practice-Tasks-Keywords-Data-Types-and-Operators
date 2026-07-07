# ============================================
# Python Practice Tasks
# Keywords, Data Types, and Operators
# ============================================

# ============================================
# KEYWORDS
# ============================================

import keyword

print("----- KEYWORDS -----")

# 1. Print all Python keywords
print("Python Keywords:")
print(keyword.kwlist)

# 2. Check whether 'while' is a keyword
print("\nIs 'while' a keyword?", keyword.iskeyword("while"))

# 3. Check whether 'hello' is a keyword
print("Is 'hello' a keyword?", keyword.iskeyword("hello"))

# 4. Five valid variable names
student_name = "Balaji"
student_age = 21
marks1 = 95
_total = 500
collegeName = "CIT"

print("\nValid Variable Names:")
print(student_name)
print(student_age)
print(marks1)
print(_total)
print(collegeName)

# 5. Five invalid variable names (Examples)
print("\nInvalid Variable Names:")
print("1. 1name --> Cannot start with a number")
print("2. my-name --> Hyphen (-) is not allowed")
print("3. class --> 'class' is a keyword")
print("4. first name --> Spaces are not allowed")
print("5. @value --> Special characters are not allowed")


# ============================================
# PRIMITIVE DATA TYPES
# ============================================

print("\n\n----- PRIMITIVE DATA TYPES -----")

# 1. Create variables
a = 10
b = 5.5
c = True
d = 2 + 4j
e = None

print("Integer:", a)
print("Float:", b)
print("Boolean:", c)
print("Complex:", d)
print("None:", e)

# 2. Display data types
print("\nData Types:")
print(type(10))
print(type(5.5))
print(type(True))
print(type(2 + 4j))
print(type(None))

# 3. Store age, height and exam result
age = 21
height = 5.8
exam_result = True

print("\nStudent Details:")
print("Age:", age)
print("Height:", height)
print("Exam Result:", exam_result)

# 4. User input type before and after conversion
num = input("\nEnter a number: ")

print("Before conversion:", type(num))

num = int(num)

print("After conversion:", type(num))

# 5. Arithmetic using int and float
x = 20
y = 5.5

print("\nArithmetic using int and float")
print("Addition:", x + y)
print("Subtraction:", x - y)
print("Multiplication:", x * y)
print("Division:", x / y)


# ============================================
# OPERATORS
# ============================================

print("\n\n----- OPERATORS -----")

num1 = 20
num2 = 5

# 1. Arithmetic operators
print("\nArithmetic Operators")
print("Addition:", num1 + num2)
print("Subtraction:", num1 - num2)
print("Multiplication:", num1 * num2)
print("Division:", num1 / num2)

# 2. Floor division, Modulus, Exponent
print("\nSpecial Arithmetic Operators")
print("Floor Division:", num1 // num2)
print("Modulus:", num1 % num2)
print("Exponent:", num2 ** 3)

# 3. Comparison operators
print("\nComparison Operators")
print(">", num1 > num2)
print("<", num1 < num2)
print("==", num1 == num2)
print("!=", num1 != num2)

# 4. Logical operators
a = True
b = False

print("\nLogical Operators")
print("a and b =", a and b)
print("a or b =", a or b)
print("not a =", not a)

# 5. Assignment operators
value = 10

value += 5
print("\nAfter += :", value)

value *= 2
print("After *= :", value)

# 6. Predict the outputs
print("\nPredicted Outputs")
print("5 + 2 * 3 =", 5 + 2 * 3)
print("(5 + 2) * 3 =", (5 + 2) * 3)
print("10 // 3 =", 10 // 3)
print("10 % 3 =", 10 % 3)
print("2 ** 5 =", 2 ** 5)

print("\nProgram Executed Successfully!")