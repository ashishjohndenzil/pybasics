limit = int(input("Enter the limit: "))
print("enter number")
for i in range(1, limit+1):
    if i % 2 == 0:
        print(i, "is even")
    else:
        print(i, "is odd")
    