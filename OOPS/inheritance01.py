"""
    inheritance : 
"""
class Animal:
    def __init__(self , name)->None:
        self.name=name

    def speak(self):
        print(f"{self.name} makes a sound \n")

    
class dog(Animal):
    def speak(self):
        print(f"{self.name} Barks \n")

    def runs(self,speed=5):
        if speed<20:
            print(f"{self.name} is slow \n")
        else:
            print(f"{self.name} is fast")

class cat(Animal):
    def speak(self):
        print(f"{self.name} Meow \n")

    def runs(self):
            print(f"{self.name} is moderately fast \n")

'''
                                 -------Method OverRiding-------
'''
puppy1 = dog ("badBoy") #inherits from animal 
puppy1.speak()          #override: uses speak() from dog , if it isnt present it will use speak() from animal , private cant be inherited


''' 
                                 -------Method Overloading-------
'''

A1= Animal("Tiger")
A1.speak()
puppy1.runs()
puppy1.runs(24)