class Animal:
    def getName(self):
        pass
    def getNumberofLegs(self):
        pass

class Dog(Animal):

    def __init__(self,name):
        self.name = name

    def getName(self):
        return self.name

    def getNumberofLegs(self):
        return 4

d = Dog("Moti")            
print("Name of the Dog:", d.getName())
print("Number of legs :", d.getNumberofLegs())