class Car:
    def __init__(self, name, brand, color, year):
        self.name = name
        self.brand = brand
        self.color = color
        self.year = year

        print("Car Name =", self.name)
        print("Brand =", self.brand)
        print("Color =", self.color)
        print("Year =", self.year)

        if self.year < 2000:
            print(self.name, "should go in scrap")

      

c1 = Car("Fortuner", "Toyota", "Black", 2021)
c2 = Car("Mercedes", "Mercedes-Benz", "White", 1998)
c3 = Car("BMW", "BMW", "Blue", 2022)
c4 = Car("Thar", "Mahindra", "Red", 1999)
c5 = Car("Swift", "Maruti Suzuki", "Silver", 2020)