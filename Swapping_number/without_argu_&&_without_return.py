def swap():

    x = int(input("Enter x value :: "))
    y = int(input("Enter y value :: "))

    print("---------------------------")

    print("Befpre swapping a :: ",x)
    print("Before swapping b :: ",y)

    print("---------------------------")


    x,y = y,x

    print("After swapping a becomes :: ",x)
    print("After swapping b becomes :: ",y)

swap()