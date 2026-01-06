class students:

    def __init__(self , name , age , gender):

        self.name = name
        self.age = age
        self.gender = gender

    def __str__(self):

        return f"{self.name}({self.age})({self.gender})"
    
p1 = students("Mohit",24,"Male")

print(p1.name)
print(p1.age)
print(p1.gender)


print(f"The student name is {p1.name} and age is {p1.age} and gender is {p1.gender}.")