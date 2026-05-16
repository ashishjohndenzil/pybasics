items = []

n = int(input("How many items: "))

for i in range(n):
    item = input("Enter item: ")
    items.append(item)

items.clear()

print("List after clear:", items)