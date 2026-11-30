#CReate a student dictionary to store a student details.
student = {
    "Name" :"Rahul",
    "Age" : 20 ,
    "Branch" :"Computer Engineering"
}
print("Student Information", student)

#2 Display the student age
print("student Age", student["Age"])

# Create a dictionary named products with the following data . laptop = 5000, mouse = 500, keyboard =1000
products = {
    "Laptop" : 5000,
    "Mouse": 500,
    "Keyboard" :1000
}
#Display the price of mouse
print("Mouse Price", products["Mouse"])

#Update the price of keyboard to 1200.

products["keyboard"] = 1200
print("Updated Keyboard Price :", products["keyboard"])

#write a fuction calculated_grade  () that accept marks and returns. a for marks >= 90, B for marks>=75 C for marks >= 50 F for marks <50
def calculate_grade(marks):
    if marks >= 90:
        return "A"
    elif marks >= 75:
        return "B"
    elif marks >= 50:
        return "C"
    else:
        return "F"

#Accepts marks from user 
marks = int(input("Enter your marks :"))
print("Your Grade is", calculate_grade(marks))

#Write a function reverse_number() that accepts an integer and returns the reversed number.

def reverse_number(num):
    reverse = 0

    while num > 0:
        digit = num % 10
        reverse = reverse *10 + digit
        num = num // 10
    return reverse

n = int(input("Enter a number:"))
print("Reversed Number :", reverse_number(n))

 
