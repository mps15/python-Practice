import os 

dir_name = "my_new_File"

if not os.path.exists(dir_name):

# create directories---------
    os.mkdir(dir_name)
    print(f"Directory is : '{dir_name} created successfully.'")

else:
    print(f"Directory is '{dir_name}' already exists.")

# list directories ------

print("current dir contents = ", os.listdir())

# delete the directories ----
os.rmdir(dir_name)
print(f"Directories is '{dir_name} removed here!!'")
