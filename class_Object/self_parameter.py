class person:

    def __init__(MyObject, name, age):

        MyObject.name = name
        MyObject.age = age

    def Myfunc(abc):

        print(f"Hello my name is : {abc.name} , age is : {abc.age}")

p1 = person("Mohit",34)

p1.Myfunc()

# modify the age -------

p1.age =40

p1.Myfunc()

# delete the age in given -----

del p1.age

print(p1.age)