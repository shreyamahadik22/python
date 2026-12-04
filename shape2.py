import math

class Shape:
    def calc_area():
        pass
    def calc_peri():
        pass

class Circle(Shape):

    def __init__(self,r):
        self.r = r

    def calc_area(self):
        return math.pi  *r *r    

    def calc_peri(self):
        return 2*math.pi*r

r = int(input("Enter Value of Radius :"))
c1 = Circle(r)
print("Area of Circle:", round(c1.calc_area(),2))
print("Perimeter of Circle:",round( c1.calc_peri(),2))