print("hello world")

a=10
b=20
c=(a+b)
print(c)

a=int(input("enter a first number:"))
b=int(input("enter a second number:"))

print("=== Arithmetic Operators ===")
print("a + b =", a + b)    # Addition
print("a - b =", a - b)    # Subtraction
print("a * b =", a * b)    # Multiplication
print("a / b =", a / b)    # Division
print("a % b =", a % b)    # Modulus
print("a * b =", a * b)  # Exponentiation
print("a // b =", a // b)  # Floor Division

print("\n=== Assignment Operators ===")
x = 5
print("x =", x)
x += 2
print("x += 2 ->", x)
x -= 1
print("x -= 1 ->", x)
x *= 3
print("x *= 3 ->", x)
x /= 2
print("x /= 2 ->", x)
x %= 3
print("x %= 3 ->", x)

print("\n=== Comparison Operators ===")
print("a == b :", a == b)
print("a != b :", a != b)
print("a > b  :", a > b)
print("a < b  :", a < b)
print("a >= b :", a >= b)
print("a <= b :", a <= b)

print("\n=== Logical Operators ===")
p = True
q = False
print("p and q :", p and q)
print("p or q  :", p or q)
print("not p   :", not p)

print("\n=== Bitwise Operators ===")
print("a & b  :", a & b)   # AND
print("a | b  :", a | b)   # OR
print("a ^ b  :", a ^ b)   # XOR
print("~a     :", ~a)      # NOT
print("a << 1 :", a << 1)  # Left shift
print("a >> 1 :", a >> 1)  # Right shift

print("\n=== Membership Operators ===")
lst = [1, 2, 3, 4]
print("2 in lst     :", 2 in lst)
print("5 not in lst :", 5 not in lst)

print("\n=== Identity Operators ===")
m = [1, 2]
n = [1, 2]
o = m
print("m is o     :", m is o)
print("m is n     :", m is n)
print("m is not n :", m is not n)