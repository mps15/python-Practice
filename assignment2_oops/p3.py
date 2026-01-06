#  Write a Python program to create a calculator class. Include methods for basic arithmetic operations.


class Calculator :

    #def __init__(self):

     #   print("Calculator is ready to perform operations.")

    def Add(self,a,b):

        return a+b
    
    def subtract (self, a,b):

        return a-b
    
    def multiply(self ,a ,b):

        return a*b
    
    def divide (self ,a ,b):

        if b==0:
            return "Error : Division by zero is Undefined."
        
        return a/b
    

if __name__ == "__main__":

    calc = Calculator()

    print("Simple Calculator.")

    print(f"Addition :: {calc.Add(10,5)}")
    print(f"Subtract :: {calc.subtract(10,3)}")
    print(f"Multiply :: {calc.multiply(15,5)}")

    print(f"Divide :: {calc.divide(25,5)}")

    print(f"Division by Zero :: {calc.divide(199,0)}")

    