# using function-----

def recersionNum(n):
    
    if(n<=1):
        return n
    
    return n + recersionNum(n-1)

n = int(input("Enter Number = "))

print("factorial result = ",recersionNum(n))