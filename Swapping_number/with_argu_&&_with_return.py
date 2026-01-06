# with argument and with return value---

def swap(x,y):

    print("Before swapping a value :",x)
    print("Before swapping a value : ",y)

    print("---------------------------")

    x,y = y,x
    
    return x,y

a = int(input("Enter a value a : "))
b = int(input("Enter a value b : "))


print("---------------------------")

a,b = swap(a,b)

print("After Swapping a becomes :  ",a)
print("After a Swapping a becomes : ",b)