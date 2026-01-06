try:
    evenNum = [2,4,6,8,0]

    print(evenNum[5])

except ZeroDivisionError:
    print("Denominator cannot be zero")

except IndexError:
    print("Index out of Bound.")