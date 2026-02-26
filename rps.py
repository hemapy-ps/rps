# Create a rock, paper, scissor game
import random
#from colorama import init,  Fore
#init(autoreset=True)

# 3 options to take from
choices = ["rock","paper","scissors"] 
player_score = 0
computer_score = 0

print("Welcome to rock, paper, scissors game\n")

while True:
    # add a score
    print(f"Your score is: {player_score} | your opponent score is:{computer_score}")
    # needed to take the users input so they can select
    player = input("Choose either rock, paper, or  scissors:").lower()
    if player == "quit": 
        print("Thanks for Playing\n")
        print("Final score")
        print(f"Your score is: {player_score} | your opponent score is:{computer_score}")

        break
    if player not in choices:
        print("This is not an option. Please choose either rock, paper or scissors\n")
        continue
    #     print("Invalid input please choose a correct one")

    # Need to give random choice to computer
    computer = random.choice(choices)
    print("Your opponent chooses:",computer)
    # Need to create what to do depending on different outcomes
    if player == computer:
        print("Oh its a tie!\n") 

    elif player == "rock" and computer == "scissors":
        print("You win Rockstar!\n")
        player_score += 1
    elif player == "scissors" and computer == "paper":
        print("You really cutting down your opponent you win!\n")
        player_score += 1


    elif player == "paper" and computer == "rock":
        print("You really cover your opponent you win!\n") 
        player_score += 1

    else:
        print("haha - you loose! Better luck next time!\n")
        computer_score += 1    

    # player_opt = input("Do you want to continue y or n:").lower()  
    # if player_opt == "y":
    #     continue
    # else:
    #     break    