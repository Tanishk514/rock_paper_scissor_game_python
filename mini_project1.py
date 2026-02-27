import random

choices = ["rock", "paper", "scissor"]

user = input("Enter rock, paper or scissor: ").lower().strip()

computer = random.choice(choices)

print("Computer chose:", computer)


if user not in choices:
    print("Invalid choice! Please choose rock, paper, or scissor.")

elif user == computer:
    print("It's a match (Draw) ")

elif (user == "rock" and computer == "scissor") or \
     (user == "paper" and computer == "rock") or \
     (user == "scissor" and computer == "paper"):
    print("You win")

else:
    print("Computer wins")