class person:

    name = ""
    age = 0

#  create objects of class

person1 = person()    # generate constructor----  it is define object using parenthisis

person1.name = "Mohit"
person1.age = 25

print("Person name is :: ",person1.name)

print(f"Person name is :: {person1.name} and age is :: {person1.age}")