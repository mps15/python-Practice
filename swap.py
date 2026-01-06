"""def swap(x,y):

    temp = x

    x = y

    y = temp

x = 2

y = 3

swap(x,y)

print(x)
print(y)"""

def swap():

    x = int(input("Enter the x value :: "))
    y = int(input("Enter the y value :: "))

    print("Before swaping a :",x)
    print("Before swaping b :",y)

    x,y = y,x
    return x,y

a,b = swap()

print("After swaping a = ",a)
print("After swaping b = ",b)