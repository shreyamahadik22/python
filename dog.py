class Dog:
    def __init__(self ,dog_name,breed):
        self.dog_name = dog_name
        self.breed =breed

    def unique_name(self,name):
        self_dog_name = self.dog_name + name
        # print("Name =" ,self.dog_name)

    def dog_breed(self, breed):
        self.breed =self.breed + breed 
        # print("Breed =",self.breed)


d1 = Dog("Moti", "German Shepherd")
d2 = Dog("Tommy", "Labrador")
d3 = Dog("Rocky", "Pug")
d4 = Dog("Bruno", "Bulldog")
d5 = Dog("Sheru", "Golden Retriever")

print("Name =", d1.dog_name)
print("Breed =", d1.breed)

print("Name =", d2.dog_name)
print("Breed =", d2.breed)

print("Name =", d3.dog_name)
print("Breed =", d3.breed)

print("Name =", d4.dog_name)
print("Breed =", d4.breed)

print("Name =", d5.dog_name)
print("Breed =", d5.breed)

