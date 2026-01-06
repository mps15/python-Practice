fruits = ["Apple", "Banana" , "Cherry" , "Mango","ear" , "pen"]

new_list = []

for x in fruits : 
    
    if "e" in x:
        
        new_list.append(x)
        
print(new_list)        


#  code write only one line ------


name = ["Mohit","Rohit","Piyush","Ayush"]

new_nameList = [ x for x in name if "h" in x]

print(new_nameList)