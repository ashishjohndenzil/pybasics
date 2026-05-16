items = []

n = int(input("How many items: "))

for i in range(n):
    item = input("Enter item: ")
    items.append(item)

remove_item = input("Enter item to remove: ")

items.remove(remove_item)

print("Updated List:", items)