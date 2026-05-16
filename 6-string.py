# program to demonstarte manipulating strings

centre= "Nestsoft Technologies"

print('string :', centre)
print("First character:", centre[0])
print("Last character:", centre[-1])
print("Second last character:", centre[-2])
print('joining characters 2 to 4')
print('with last 2 characters:',centre[2] + centre[3] + centre[4] + centre[-2] + centre[-1])
print('first 5 characters:', centre[0:5])
print('last 5 characters:', centre[len(centre)-5:len(centre)])
print('reverse of string:', centre[::-1])


