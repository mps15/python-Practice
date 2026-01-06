
# create a parent class

class Person :

    def __init__(self,name,age):

        self.name = name
        self.age = age
    
    # create a show function to print a parent class

    def show(self):

        print("Name : ",self.name)

        print("Age :: ", self.age)


# create Child class

class student(Person):
    pass

s = student("Mohit",25)

s.show()
