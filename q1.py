a = int(input("Enter value for a: "))
b = int(input("Enter value for b: "))

print("Before Swap")
print("a =", a)
print("b =", b)


a = a + b
b = a - b
a = a - b

print("After Swap")
print("a =", a)
print("b =", b)
