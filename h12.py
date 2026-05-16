items = []

n = int(input("How many items: "))

for i in range(n):
    item = input("Enter item: ")
    items.append(item)

new_item = input("Enter new item: ")
position = int(input("Enter position: "))

items.insert(position, new_item)

print("Updated List:", items)