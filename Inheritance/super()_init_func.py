# create parent class ---

class Parent :

    def __init__(self,fname ,lname):
        
        self.firstname = fname
        self.lastname = lname

    def show(self):
        
        print("First Name is :: ",self.firstname)

        print("Last Name is  :: ",self.lastname)

class childClass(Parent):

    def __init__(self,fname,lname):
        super(). __init__(fname,lname)


s = childClass("Mohit","Prkash Singh")

s.show()