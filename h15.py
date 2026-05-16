items = []

n = int(input("How many items: "))

for i in range(n):
    item = input("Enter item: ")
    items.append(item)

print("First 2 elements:", items[:2])
print("Last 3 elements:", items[-3:])