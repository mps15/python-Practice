#  P2::Write a  Python program to create a person class. Include attributes like name, country and date of birth. Implement a method to determine the person's age.


from datetime import date

class Person:

    def __init__(self,name,country,date_of_birth):

        self.name = name
        self.country = country
        self.date_of_birth = date_of_birth

    def calculate_age (self):

        today = date.today()

        birth_year , birth_month , birth_day = self.date_of_birth

        age = today.year - birth_year - ((today.month , today.day) < (birth_month , birth_day))

        return age
    
if __name__ == "__main__":

    person = Person(name = "Sam", country= "USA", date_of_birth=(1999 ,3 ,15))

    print(f"name :: {person.name}")
    print(f"Age :: {person.calculate_age()}")

    print(f"Country :: {person.country}")