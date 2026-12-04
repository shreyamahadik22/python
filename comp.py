# class Company:
#     def get_company_name(self):
#         print("In parent class company")
#         return "Google"

# class Employee(Company):
#     def info(self):
#         c_name = super().get_company_name()
#         print("Company Name :", c_name)

# emp = Employee()
# emp.info()
# emp.get_company_name()

# class Vehicle:
#     def Vehicle_info(self):
#         print("Inside Vehicle class")

# class Car(Vehicle):
#     def car_info(self):
#         print("Inside Car class")

# c1 = Car()
# c1.Vehicle_info()
# c1.car_info()       

   
# class Mother:
#     def Mother_name(self):
#         print("Mother Name is Sunita")


# class Father(Mother):
#     def Father_name(self):
#         print("Father Name is Sunil")


# class Child(Mother):
#     def Child_Name(self):
#         print("Child Name is Shreya")


# # Creating objects
# m1 = Mother()
# f1 = Father()
# c1 = Child()

# Calling methods
# m1.Mother_name()

# f1.Mother_name()
# f1.Father_name()

# c1.Mother_name()
# c1.Child_Name()
 
class Vehicle:
    def vehicle_info(self):
        print("Inside Vehicle class")

class Car(Vehicle):
    def car_info(self):
        print("Inside Car class")


class Truck(Vehicle):
    def truck_info(self):
        print("Inside Truck class")

class SportsCar(Car ,Vehicle):
    def sports_car_info(self):
        print("Inside SportsCar class")

s_car = SportsCar()
s_car.vehicle_info()  
s_car.car_info()
s_car.sports_car_info()    

class Vehicle:
    def info(self):
        print("This is Vehicle")

class Car(Vehicle):
    def car_info(self,name):
        print("Car name is :",name)

class Truck(Vehicle):
    def truck_info(self,name):
        print("Truck name is :", name)

obj1 = Car()
obj1.info()
obj1.car_info('BMW')

obj2 = Truck()
obj2.info()
obj2.truck_info('Ford')
