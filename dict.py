# student_dict = {
#     "roll_no" : 12,
#     "name" :"ram",
#     "std" : 9,
#     "marks" : 90,
#     "marks" : 100
# }
# print(student_dict)

# roll  = student_dict["roll_no"]
# print("roll no = ", roll)

# roll_get = student_dict.get("roll_no")
# print("by using get function roll no = ", roll_get)

# allkeys = student_dict.keys()

# for student_key in student_key():
# #     print(student_key)

# # create a new dictionary - employees

# # emp_id
# # emp_name
# # emp_dept
# # emp_salary
# # emp_exp

# employee_dict = {
#     "emp_id" : 122,
#     "emp_name": "Anita",
#     "emp_dept":"Healthcare",
#     "emp_salary": 40000,
#     "emp_exp":2
# }
# print(employee_dict)

# # Q1: Add employee joining date
# employee_dict["emp_joinDT"] = "2026-11-27"
# print("Updated Employee Details:", employee_dict)

# # Q2: Get employee department
# dept = employee_dict.get("emp_dept")
# print("Emp dept:", dept)

# # Q3: Get all dictionary keys
# keys = employee_dict.keys()
# print("Keys:", keys)

# # Q4: Get all dictionary values
# values = employee_dict.values()
# print("Values:", values)

# @deco_example
# def greet():
#     print("Hello World")
#     greet()


# def deco_example(func):
#     def wrapper():
#         print("Before ")
#         func()
#         print("After")
#     return wrapper    

# @deco_example
# def greet():
#     print("Hello World")

# greet()

def changecase(func):
    def myinner():
        return func().upper()
    return myinner

@changecase
def myfunction():
    return "Hello World"

@changecase
def otherfunct():
    return "bye bye"

print(myfunction)
print(otherfunct)