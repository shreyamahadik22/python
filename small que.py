# for  x in range(1,11):
#     print(5*x)

# a = 10
# b = 20

# temp = a
# a = b
# b =  temp
# print(a ,b)

# Find the greatest number of three numbers
# a = 10
# b = 20 
# c = 30
# print(max(a,b,c))

# a = 10
# b =20
# c =30

# if(a>b and a>c):
#     print("greater no", a)
# elif(b>a and b>c):
#     print("greater no",b)   
# elif(c>a and c>b) :
#     print("greater no",c)   

# Conversion of temperature fahrehnite to celcius.

# fahrenheit = float(input("Enter temperature in Fahrenheit: "))

# celsius = (fahrenheit - 32) * 5 / 9

# # print("Temperature in Celsius:", celsius)

# text ="hello world"
# vowels = "aeiou"
# cnt = 0
# vowellist =[]

# for char in text.lower():
#     if  char in vowels:
#         if char not in vowellist:        #to not print double vowels   
#             vowellist.append(char)
#             cnt = cnt+1
# print("list of vowels =",vowellist )


# num_list =[34, 45,90,55,80,12]
# list_5 =[]
# for num in num_list:
#     if num % 5 == 0:
#         list_5.append(num)
# print(list_5)

# num_list = [34,45,45]
# unique_list= list(set(num_list))
# print(unique_list)

# # leap_year = [2012,2006,2004,2008,2011]
# # leap_year = (input("Enter a year:"))
# # for year in leap_year:
# #     if year % 400 == 0 or (year % 4 == 0):
# #         print(year, "is a Leap Year")
# #     else:
# #         print(year, "is not a Leap Year")



# # year = int(input("Enter a year: "))

# # if year % 400 == 0 or (year % 4 == 0 and year % 100 != 0):
# #     print(year, "is a Leap Year")
# # else:
# #     print(year, "is not a Leap Year")

# # for row in range(1,7):
# #     for num in range(row):
# #         print(num , end = " ")

# #     print("\n")

# num = 123321
# rev_num = 0
# temp =num
# while num >0 :

#     digit = num%10
# #     rev_num = rev_num *10 +digit 
# #     num = num // 10
# #     print("rev no = " ,rev_num)
# #     print("temp =", temp)
# #     if rev_num == temp:
# #         print(" yes .No. is palinodrome")
# #     else :
# #         print("No.is not palinodrome")
    
# b =0
# a = int(input("Num:"))

# for i in range(1 , a+1):
#     b= b+ i

# print(b)

# list = [10, 5, 55,89]
# largest = list[0]
# for num in list:
#     if num :
#         largest = num
# print("largset =" , largest)

# # Count of even number and odd number using list 
# list = [10, 20, 21,32,43,54,65,67,89,90,76,87]
# even_count = 0
# odd_count = 0
# for num in list:
#     if num %2 == 0:
#         even_count = even_count+1
#     else:
#         odd_count = odd_count+1
# print("count of even numbers =", even_count)
# print("count of odd numbers =", odd_count)

# num1 =10
# num2 = 20

# def addition(num1,num2):
#     sum = num1+num2
#     print("sum = ",sum)

# addition(num2,num1)

# def subtraction(num1,num2):
#     sub= num2-num1
#     print("sub = ",sub)
# subtraction(num1,num2)

# def division(num1,num2):
#     div= num2/num1
#     print("div= ",div)
# division(num1,num2)

# def multiplication(num1,num2):
#     mul= num2*num1
#     print("mul= ",mul)
# multiplication(num1,num2)

#temperature conversion function.

# def celsius_to_fahrenheit(celsius):
#     return (celsius * 9/5) + 32

# def fahrenheit_to_celsius(fahrenheit):
#     return (fahrenheit - 32) * 5/9

# c = float(input("Enter temperature in celcius:"))
# f = celsius_to_fahrenheit(c)

# print(f"{c}°C = {f}°F")
# print(f"{f}°F = {c}°C")

# r = 16 
# area_circle= 3.14*r**2
# print("Area of circle =",area_circle)

# radius = 4

# def area_circle (radius ,pi  = 3.14): #pi is a default parameter
#     area = pi*radius*radius
#     print("area of circle =",area)

# area_circle(radius)    

# rate_interest = 3
# principal = int(input("enter amount:"))
# time_period = float(input("enter time period :"))
# Simple_interest =((rate_interest* principal * time_period)/100)

# print("simple interst =",Simple_interest)


# def simple_interest(principal, rate, time):
#     interest = (principal * rate * time) / 100
#     return interest

# rate_interest = int(input("enter a rate of interest:"))

# principal = int(input("Enter amount: "))
# time_period = float(input("Enter time period: "))

# result = simple_interest(principal, rate_interest, time_period)

# print("Simple Interest =", result)

# print dictionary their countries and  capitals.
# country_capitals = {
#     "India": "New Delhi",
#     "USA": "Washington, D.C.",
#     "France": "Paris",
#     "Japan": "Tokyo",
#     "Germany": "Berlin",
# }
# def getCapital(countries,country):
#     capital = countries.get(country)

#     print(country, ":", capital)

# # getCapital(country_capitals,"India")

# Student_dict = {
#     "riya" : "90": "01",
#     "priya" : "88 : "02",
#     "siya"  :"72" : "03",
#     } 
# def getmarks(student_name ,marks):
#     marks= student_name.get (marks)  
#     print("student name ", ":" marks)
# getmarks(student_name ,"riya")    





Student_dict = {
    "riya": {"marks": 90, "roll_no": "01"},
    "priya": {"marks": 88, "roll_no": "02"},
    "siya": {"marks": 72, "roll_no": "03"}
}

def getmarks(student_dict, student_name):
    marks = student_dict[student_name]["marks"]
    print("Student name:", student_name)
    print("Student marks:", marks)

getmarks(Student_dict, "riya")
