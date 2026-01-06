#  P4::Write a Python program to create a class that represents a shape. Include methods to calculate its area and perimeter. Implement subclasses for different shapes like circle, triangle, and square.


import math

class Represent_shap:

    def area (self):
        raise NotImplementedError("subclass must inplement abstract method")
    
    def perimeter (self):
        raise NotImplementedError("Subclass must implement abstract method")
    
#circle subclass----

class Circle(Represent_shap):

        def __init__(self,radius):
            self.radius = radius

        def area(self):
            return math.pi * self.radius ** 2
        
        def perimeter(self):
            return 2 * math.pi * self.radius

# Square subclass-----

class Square(Represent_shap):
     
    def __init__(self,side):
        self.side = side
    
    def area(self):
         
        return self.side * self.side

    def perimeter(self):
         
        return 4 * self.side

# Triangle subclasses-----------

class Triangle (Represent_shap):
     
    def __init__(self,a,b,c):
          
        self.a = a
        self.b = b
        self.c = c

    def area(self):
         
        s = (self.a + self.b + self.c) / 2

        return math.sqrt(s * (s - self.a) * (s - self.b) * (s - self.c))
    
    def perimeter(self):
         
        return self.a + self.b + self.c


# explain -----

if __name__ == "__main__":
     
    print("Calculate the value ---")

    # Circle 

    circle = Circle(radius = 5)


    print(f"Circle : Area is {circle.area() :.2f} , Perimeter : {circle.perimeter() :.2f}")


    # Square -------

    square = Square(side = 4)

    print(f"Square - Area : {square.area() : .2f} and Perimeter is : {square.perimeter() : .2f}")



    # Triangle -------

    triangle = Triangle(a=3 , b=4 ,c=5)

    print(f"Triangle - Area : {triangle.area() : .2f} and Perimeter is : {triangle.perimeter() : .2f}")