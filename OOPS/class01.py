class student:
   #attribute
    def __init__(self, name, age, grade):
       self.name = name
       self.age = age
       self.grade = grade

    #method
    def display_info(self):
        print(f"Name: {self.name}, \nAge: {self.age}, \nGrade: {self.grade}")

my_student = student("John", 20, "A")
my_student.display_info()

class car:
    wheels=4,
    brand="Toyota"

    def __init__(self, model, year):
        self.model=model
        self.year=year

    def display_info(self):
        print(f"Brand: {self.brand}, Model: {self.model}, Year: {self.year}, Wheels: {self.wheels}")