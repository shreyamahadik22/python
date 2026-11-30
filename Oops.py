# class Person:
#     dept ="COMP"
#     def __init__(self,name, age):
#         self.name = name
#         self.age = age
#     def getAge(self):
#         return self.age

# p1 = Person("shreya", 10) 
# p_name = p1.name
# # p_age = p1.age
# print("Name =", p_name)
# p_age = p1.getAge()
# print("Age =", p_age)

# p_dept =p1.dept
# print("Department =", p_dept)
import math
class circle_area:
    def __init__(self,r):
        self.r =r

    def area(self):
        return math.pi*self.r*self.r

    def perimeter(self):
        return 2*math.pi*r
r = int(input("enter radius:")) 
circle1 = circle_area(r)   

print("Area of circle :", round(circle1.area())) #using  round function for round off values
print("Perimeter of circle:",round( circle1.perimeter()))



