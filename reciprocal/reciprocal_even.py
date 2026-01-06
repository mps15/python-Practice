#program to print the reciprocal of even numbers

start = int(input("Enter the  number start ::"))

end = int(input("Enter the  end number :: "))

def reciprocal_even_number(start,end):
    for num in range(start , end+1):
        if num % 2 == 0:
            reciprocal = 1/num

            print(f"Number :: {num} , Reciprocal : {reciprocal : .4f}")

reciprocal_even_number(start,end)
        
