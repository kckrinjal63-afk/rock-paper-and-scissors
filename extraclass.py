import random
computer = random.choice(["scissors", "paper", "rock"])

choices = ["scissors", "paper", "rock"]

user = input("Enter your choice (scissors, paper, rock): ")

if user == "scissors":
    if computer == "scissors":
        print("It's a tie!")
    elif computer == "paper":
        print("You lose!")
    else:
        print("You win!")


elif user == "paper":
    if computer == "scissors":
        print("You lose!")
    elif computer == "paper":
        print("It's a tie!")
    else:
        print("You win!")

elif user == "rock":
    if computer == "scissors":
        print("You win!")
    elif computer == "paper":
        print("You lose!")
    else:computer == "rock"
    print("It's a tie!")

else:
    print("Invalid choice. Please choose scissors, paper, or rock.")

    

