#Implement a Python program to print Series Alphabets

alphabet = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"

print(" ".join(alphabet))


# with for loop---

for letter in range(65,91):
    
    print(chr(letter) , end=" ")