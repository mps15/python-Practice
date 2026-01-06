def swap():

    x = int(input("Enter x value : "))
    y = int(input("Enter y value : "))

    print("---------------------------")

    print("Before swapping : ",x)
    print("Before swapping : ",y)

    print("---------------------------")

    x,y = y,x
    return x,y

a,b = swap()

print("After a swapping becomes : ",a)
print("After a swapping becomes : ",b)