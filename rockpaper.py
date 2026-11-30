
computer = 1

while True:

    print("1. Rock")
    print("2. Paper")
    print("3. Scissors")

    player = int(input("Enter your choice: "))

    if computer == 1:
        print("Computer chose Rock")

    elif computer == 2:
        print("Computer chose Paper")

    else:
        print("Computer chose Scissors")

    if player == computer:
        print("It's a Tie!")

    elif player == 1 and computer == 3:
        print("You Win!")

    elif player == 2 and computer == 1:
        print("You Win!")

    elif player == 3 and computer == 2:
        print("You Win!")

    elif player >= 1 and player <= 3:
        print("Computer Wins!")

    else:
        print("Invalid Choice!")

    computer = computer + 1

    if computer == 4:
        computer = 1

    again = input("Play again? yes/no: ")

    if again == "no":
        break


    