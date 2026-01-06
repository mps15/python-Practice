def reciprocal_odd_num(start,end):

    for num in range (start ,end):

        if num % 2 != 0:
            
            reciprocal = 1/ num

            print(f"number :: {num} , reciprocal_Value :: {reciprocal :.4f}")

start = int(input("Enter start odd number :: "))
end = int(input("Enter end value :: "))

reciprocal_odd_num(start,end)
