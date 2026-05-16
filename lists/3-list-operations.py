# we can do many functions and operations on the item of a list

puple = ['anil kumar']
marks =['maths',85,'science',88,'geography',76,'language',92]
print('student name :',puple[0])
print('marks in all subjects:')
print(marks)
print('plus operation:',puple + puple)
print('multiply operation:',puple * 3)
print()

m=88
if m in marks: # 'in' is called the 'Membership operator'
    print('Mark %d is found in list' % m)
else:
    print('mark %d is not found in list' % m)

text='india is my country'
search = 'my'
if search not in text:
    print(search, 'is not found in string')
else:
    print(search, 'is found in string')


list1=[1, 2, 3]
list2=[1, 2, 3, 40]
list3=[1, 2, 3.0]

print('no. of items in list1:', len(list1))
print('minimimum value in list1:', min(list1))
print('maximum value in list1:', max(list1))

if list1 != list2:
    print('\n list1 and list2 are different')
    
if list1 == list3:
    print('\n list1 and list3 are same')
else:
    print('\n list1 and list3 are different')

if list1< list2:
    print('list1 contains lesser elements than list2')
print()

list1.append(4)
print('list1 after adding a new item:', list1)

list1.remove(2)
print('list1 after removing an item:', list1)
list1.insert(2, 5)
print('list1 after inserting an item at index 2:', list1)
del list1[1] #remove an item from list1 at position 1
print(list1)
list1[0]=100 # update item at position 0
print(list1)
del list1 # remove list1 from memory
print(list1)

