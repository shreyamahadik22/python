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


