# x = 10  # Global variable

# def show():
#     print("Inside function:", x)  # Accessing global variable

# show()
# print("Outside function:", x)



# 222222222222222222222222222222
# import math

# number = float(input("Enter a number = "))

# square_root = math.sqrt(number)

# print(f"The square root of {number} is {square_root}")


#333333333333333333333333333333333333


"""s = input("Enter the character :")

i =0

s1 = ""

for x in s:

    if s.index(x) == i:

        s1 = s1+x

    i = i+1 

print(s1)       """

"""text = input("Enter the number : ")

checked = [ ]

print("Duplivate characters is : ")

for char in text:

    if text.count(char) > 1 and char not in checked:

        print(char)

        checked.append(char)"""



def second_highest(numbers):

    unique_numbers = list(set(numbers))
    unique_numbers.sort(reverse=True)

    # check if there is second largest number

    if len(unique_numbers)>1:
        return unique_numbers[1]
    
    else:
        return "No Second highest number Found!!!"
    

numbers = [23,3,43,433,22,3422]

print("Second highest number = ",second_highest(numbers))
