# Python Program to check if a Number Is Positive Or Negative

## using Brute force -----
n = int(input("Enetr a number = "))

if(n>0):
    print("Positive Number.")

elif(n<0):
    print("Negative Number.")
    
else:
    print("number is Zero.")        
    
    
## using Nasted if else statement-------

num = int(input("Enter the number = "))

if(n>=0):
    
    if(n==0):
        print("Zero number")
    
    elif(n>=0):
        print("Positive Number.")
        
else:
    print("Negative Number.")                
    