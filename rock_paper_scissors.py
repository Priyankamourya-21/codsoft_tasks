# rock paper scissors game


import random

# step 1 : create chioce
choices = ["rock","paper","scissors"]

# step 2 : initialize scores
user_score = 0
computer_score = 0

# step 3 start the game
while True:
    print("\n--ROCK PAPER SCISSROS GAME--")
    print("1. Rock")
    print("2. Paper")
    print("3. Scissors")

# step 4 take user input
    user = input("Enter your choice:").lower()

# step 5 check user input
    if user not in choices:
       print("invalid choice! Please try again")
       continue
    
# step 6 computer selection
    computer = random.choice(choices)

    print("Your choice:",user)
    print("Computer choice:",computer)

# step 7 game logic
    if user == computer:
       print("It's a Tie!")

    elif(
        (user == "rock" and computer == "scissors")or
        (user == "paper" and computer =="rock")or
        (user == "scissors" and computer == "paper")
    ):
         print("Congratulatons! You Win!")
         user_score += 1
    else:
          print("Computer Wins!")
          computer_score +=1

# step 8 display score 
    print("\nYour Score:",user_score)
    print("Computer Score:",computer_score)

# step 9 play again 
    play_again = input("Do you want to play again?(yes/no):").lower()

    if play_again !="yes":
         print("\nThanks for playing!")
         break



