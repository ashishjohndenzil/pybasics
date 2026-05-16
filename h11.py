items = []

n = int(input("How many items: "))

for i in range(n):
    item = input("Enter item: ")
    items.append(item)

new_item = input("Enter new item to append: ")

items.append(new_item)

print("Updated List:", items)