number = int(input("Enter rows = "))

for i in range (0,number):
    for j in range (0 , number-i-1):
        print(end = " ")

    for j in range (0,i+1):
        print("*",end = " ")

    print()        



# print n for a number form-----

n = int(input("Enter num : "))

for i in range (0,n):

    for j in range (0,n-i-1):

        print(end=" ")

    for j in range (0,i+1):

            print(i,end= " ")
            #print(j,end = " ")

    print()
   