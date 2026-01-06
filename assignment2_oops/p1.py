# P1:: Write a  Python program to create a class representing a Circle. Include methods to calculate its area and perimeter.

#class circle :

   # area = 0
   # perimeter = 0

#circle = 



import math

class Circle:

    def __init__ (self , radius):

        self.radius = radius

    def calculate_area(self):

        return math.pi * self.radius **2
    
    def calculate_perimeter(self):

        return 2 * math.pi * self.radius
    
if __name__ == "__main__":

    radius = float(input("Enter the radius of the Circle :: "))

    circle = Circle(radius)


    print(f"Area :: {circle.calculate_area():.2f}")

    print(f"Perimeter is :: {circle.calculate_perimeter():.2f}")


    

    


