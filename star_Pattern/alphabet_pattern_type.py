character = str(input("Enter a charcter = "))

a = ord(character)

for x in range(65,a+1):
    for j in range(65,x+1):
        
        print(chr(j),end="")
    
    print("")    