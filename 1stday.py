#print("HELLO WORLD")

# a = int(input("Enter your age: "))
# criteria_age= 18
# if a >= criteria_age:
#     print("You are eligible for voting.")
# else:
#     print("You are not eligible for voting.")


# withdraw_amt =int(input("Enter you amount:"))
# min_balance = 2000
# balance = 8000
# if withdraw_amt > balance:
#     print("Insuffiecent balance.")

# elif  balance - withdraw_amt< min_balance:
#     print("You cannot withdraw the amount.")
# else: 
#     print("transaction successful. Remaining balance :" , balance - withdraw_amt)
# balance = balance -withdraw_amt


# a = 30
# b = 20
# user_input = int(input("Enter a num for the operations.You want to perform\n1 is addition.\n 2 is subtraction. \n 3 is division \n 4 multiplication."))
# if user_input == 1:
#     print("Addition =", a+b)
# elif user_input == 2:
#     print("subtration =", a -b)
# elif user_input == 3:
#     print("Division =", a/b)
# elif user_input == 4:
#     print("Multiplication = ",a*b)
# else:
#     print("Invalid input. Please enter a number between 1 to 4.")


balance = 1000

print("1. Withdraw")
print("2. Deposit")
print("3. Show Balance")

choice = int(input("Enter your choice: "))

if choice == 1:
    amount = int(input("Enter withdrawal amount: "))
    if amount <= balance and amount > 0:
        balance = balance - amount
        print("Withdraw successful")
        print("Remaining balance =", balance)
    else:
        print("Insufficient balance")

elif choice == 2:
    amount = int(input("Enter deposit amount: "))
    if amount > 0:
        balance = balance + amount
        print("Deposit successful")
        print("Updated balance =", balance)
    else:
        print("Invalid amount")

elif choice == 3:
    print("Your balance =", balance)

else:
    print("Invalid input")
 