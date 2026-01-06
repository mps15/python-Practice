
#define the class-----
class Room:

    breadth : 0.0

    length  : 0.0

    def area(self): #define method-----

        print("area is :: ",self.breadth * self.length)

# create instances here -----

r1 = Room()


# assign the vallue here-----
r1.breadth = 10
r1.length = 10

# calling the method------

r1.area()
   