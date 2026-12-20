#stone paper scissors game

import random

choices = ["stone", "paper", "scissors"]

computer = random.choice(choices)

user = input("Enter Stone, Paper or Scissors: ").lower()

print("Computer chose:", computer)

if user == computer:
    print("Match Draw!")
elif (user == "stone" and computer == "scissors") or \
     (user == "paper" and computer == "stone") or \
     (user == "scissors" and computer == "paper"):
    print("You Win!")
elif user in choices:
    print("Computer Wins!")
else:
    print("Invalid Choice!")