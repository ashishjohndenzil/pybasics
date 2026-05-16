#read two numbers and print their sum

#int() tries to convert input string to integer type, if possible
x = int(input("enter first number: "))
y = int(input("enter second number: "))
print() # print a blank line
print(x, '+' , y, '=', x+y)
print('%d + %d = %d' %(x,y,x+y)) 
print('{} + {} = {}'.format(x,y,x+y))


