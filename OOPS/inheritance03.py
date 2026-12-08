'''
-------------Types of inheritance----------------
        1) Single Inheritance
        2) Multiple Inheritance
        3) Multilevel Inheritance
        4) Hierarchical Inheritance
        5) Hybrid Inheritance
'''

#------------Single Inheritance--------------------
class parent():
    def skill(self):
        print("can dance")
class child(parent):
    def hobby(self):
        print("gardning")

c=child()
#c.skill()
#c.hobby()

#------------Multiple Inheritance--------------------
class parent1():
    def skill(self):
        print("can sing")
class parent2():
    def estate(self):
        print("Owns real estate")
class Child(parent1,parent2):
    def employment(self):
        print("unemployed")
c1=Child()   #owns prop of multiple parents
#c1.skill()
#c1.estate()
#c1.employment()

#------------Multilevel Inheritance--------------------
class grandFather():
    def hair(self):
        print("My hair colour is black")
class father(grandFather):
    def height(self):
        print("I am tall")
class son(father):
    def occupation(self):
        print("Aura Farming")
s1=son()
#s1.occupation()
#s1.height()
#s1.hair()

#------------Hirerchial Inheritance--------------------
class mother():
    def skinColor(self):
        print("Your skin color is fair")
class daughter1(mother):
    def height(self):
        print("you are a short girl")
class daughter2(mother):
    def hairType(self):
        print("hair type : curls")

d1=daughter1()
d2=daughter2()

#d1.skinColor()
#d1.height()


#d2.skinColor()
#d2.hairType()

#------------Hybrid Inheritance--------------------
class A:
    def skill_A(self):
        print("skill_A")
class B(A):
    def skill_B(sellf):
        print("skill_B")
class C(A):
    def skill_C(self):
        print("skill_C")
class D(B,C):    #Herirchial + Multiple
    def skill_D(self):
        print("skill_D")

d1=D()
d1.skill_A()
d1.skill_B()
d1.skill_C()
d1.skill_D()


    