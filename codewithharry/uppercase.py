

'''status = 404

match status:
    case 404:
        print("Success!")
    case 200:
        print("Not Found")
    case _:
        print("Unknown Status")

row =5

for i in range (1, row+1):

    print("*"* i)

i =1 

while (i<=10):

    print (i)

    i = i+1'''


currect_pass = "1234"

while True:

    password= input("Ente passcode = ")
    if password == currect_pass:
       
       print("correct pass")

       break
    else:

        print("worng pass")
