
class Person:

    def __init__(self,name,rollNo,grade):

        self.name = name
        self.rollNo  = rollNo
        self.grade = grade

    def info(self):

        print(f"The name of student is : {self.name} , Roll Number is : {self.rollNo} and grade is :{self.grade}")

"""
student1 = Person("Mohit",2101870109007,"B")

student1.info()"""


class Person1:

    def __init__(self,name,age):

        self.name = name
        self.age = age

    def info(self):

        print(f"The name of student2 is :: {self.name} and the age :: {self.age}")

student1 = Person("Mohit",2101870901007,"B")

student2 = Person1("Ravi Kant", 23)

for x in (student1,student2):

    x.info()


