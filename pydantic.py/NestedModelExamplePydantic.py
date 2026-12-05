# from pydantic import BaseModel

# class Address(BaseModel):
#     city: str
#     zip_code:str

# class Customer(BaseModel):
#     name: str
#     address: Address

# data = {
#     "name" : "Charlie",
#     "address": {"city": "Mumbai", "zip_code": "400001"}   
# }    

# customer =Customer(**data)
# print(customer.address.city)  #Output: Mumbai

# from pydantic import BaseModel ,EmailStr, Field

# class Student_reg(BaseModel):
#     name: str =Field(min_length =3 ,max_length = 30)
#     age : int =Field(gt= 18)
#     email: EmailStr

# student = Student_reg(name= "Shreya" , age = 20 ,email =" shreyamahadik22042@gmail.com")
# print(student)  
# 
from pydantic import BaseModel ,EmailStr,Field

class Test(BaseModel):
    name :str = Field(min_length = 3, max_length = 30)

name  = input("Enter name:")
o = Test(name = name)
print(o)
