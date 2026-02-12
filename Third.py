a=(int(input("Enter the first elements:")))
b=(int(input("Enter the second elements:")))

print("Arithmetic Operators")
print("a + b =", a + b)    # Addition
print("a - b =", a - b)    # Subtraction
print("a * b =", a * b)    # Multiplication
print("a / b =", a / b)    # Division
print("a % b =", a % b)    # Modulus
print("a ** b =", a ** b)  # Exponentiation
print("a // b =", a // b)  # Floor Division

print("\nAssignment Operators")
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

print("\nComparison Operators")
print("a == b :", a == b)
print("a != b :", a != b)
print("a > b  :", a > b)
print("a < b  :", a < b)
print("a >= b :", a >= b)
print("a <= b :", a <= b)

print("\nLogical Operators")
p = True
q = False
print("p and q :", p and q)
print("p or q  :", p or q)
print("not p   :", not p)

print("\nBitwise Operators")
print("a & b  :", a & b)  
print("a | b  :", a | b)   
print("a ^ b  :", a ^ b)   
print("~a     :", ~a)      
print("a << 1 :", a << 1)  
print("a >> 1 :", a >> 1)  

print("\nMembership Operators")
lst = [1, 2, 3, 4]
print("2 in lst     :", 2 in lst)
print("5 not in lst :", 5 not in lst)

print("\nIdentity Operators")
m = [1, 2]
n = [1, 2]
o = m
print("m is o     :", m is o)
print("m is n     :", m is n)
print("m is not n :", m is not n)

print("\nTernary (Conditional) Operator")
result = "Even" if a % 2 == 0 else "Odd"
print("a is", result)
