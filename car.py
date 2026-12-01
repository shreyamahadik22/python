class Car:
    def __init__(self ,name,brand,color,year):
        self.name = name
        self.brand = brand
        self.color =color
        self.year = year

        print("Car Name =", self.name)
        print("Brand =", self.brand)
        print("Color =", self.color)
        print("Year =", self.year)


        if self.year < 2000:
            print(self.name, "should go in scrap")

        print("-------------------")


# Creating 5 objects
c1 = Car("Swift", "Maruti", "White", 2015)
c2 = Car("City", "Honda", "Black", 1998)
c3 = Car("Creta", "Hyundai", "Red", 2022)
c4 = Car("Innova", "Toyota", "Silver", 1999)
c5 = Car("Nano", "Tata", "Blue", 2005)
