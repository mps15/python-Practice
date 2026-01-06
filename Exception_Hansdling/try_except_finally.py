try:
    Numerator =10
    Denominator = 0
    
    #Denominator =2  # if not 0  then like 2 threrfore result is 5.0

    result = Numerator / Denominator

    print("The result is  :: ",result)

except:
    print("ERROR , Denominator cannot be 0")

finally:

    print("This is finally block.")