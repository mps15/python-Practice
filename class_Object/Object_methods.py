

# using function ----

class Person :

    def __init__(self,name,age):

        self.name = name
        self.age = age

    def Myfunc(self):

        print(f"Hello, My name is : {self.name} and age is = {self.age}")

p1 = Person("Sam Max",34)



p1.Myfunc()