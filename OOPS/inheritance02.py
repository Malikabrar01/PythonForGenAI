'''
                        ------------super() and method overriding------------
'''

class vehicle:
    def __init__(self)->None:
        self.brand="Porche"
        self.model=911
        self.year=2011

    def startEngine(self):
        return f"{self.brand} {self.model} started"
    def description(self):
        return f"car brand:{self.brand}\ncar model :{self.model}\nyear:{self.year} "
class car(vehicle):
    def __init__(self,brand,model)->None:
        super().__init__()   #to inherit remaining properties of parent constructor, 
        self.brand=brand
        self.model=model
    def description(self):
        parent_description=super().description()
        return f"\nparent description :\n {parent_description}  \nchild description \ncar brand:{self.brand}\ncar model {self.model}\nyear:{self.year}"
    def startEngine(self):
        return f"{self.brand} {self.model} started with push button"

c1=car("Suzuki","Alto")
v1=vehicle()
print("\n--------parent class--------")
print(v1.description())
print(v1.startEngine())

print("\n--------child class--------")
print(c1.description())
print(c1.startEngine())
