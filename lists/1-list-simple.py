fruits = ['apple', 'banana', 'cherry', 'grapes', 'guava', 'jackfruit', 'kiwi', 'mango', 'orange', 'plum']

print('full list of fruits:', fruits)
print('first item in fruits list:', fruits[0])
print('second item in fruits list:', fruits[1])
print('last item in fruits list:', fruits[-1])
print('second last item in fruits list:', fruits[-2])
print('items[1] through [3] in list fruits:', fruits[1:4])
print('alternate items from [1] through last:', fruits[1::2])
print('alternate items from [0] through last:', fruits[0::2])
print('items in reverse order:', fruits[::-1])

def product(a, b):
    return a * b

# a list can contain any type of valid python object
data = [1, 3.14159, 2+3j, 'hello', (2 > -1), None, product(5,10)]

print(data)
