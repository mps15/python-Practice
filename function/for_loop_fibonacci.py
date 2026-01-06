number = int(input("Enter the Range = "))

first_name = 0
Second_name = 1

for num in range(0,number):
    if(num<=1):
        
        NEXT = num

    else:

        NEXT = first_name + Second_name
        first_name = Second_name

        Second_name = NEXT

    print(NEXT)           