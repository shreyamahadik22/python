class Person:
    dept ="COMP"
    def __init__(self,name, age):
        self.name = name
        self.age = age
    def getAge(self):
        return self.age

p1 = Person("shreya", 10) 
p_name = p1.name
# p_age = p1.age
print("Name =", p_name)
p_age = p1.getAge()
print("Age =", p_age)

p_dept =p1.dept
print("Department =", p_dept)
