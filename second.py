import random


def get_choices():
    player_choice = input("Enter the choice(rock,paper,scissors)")
    options =["rock","paper","scissors"]
    computer_choice = random.choice(options)
    choices = {"player": player_choice, "computer":computer_choice}
    return choices

def check_win(player,computer):
    print(f"You choose {player}, Computer choose {computer}")
    if player == computer:
       return "It's a tie!"
    elif player == "rock":
     if computer =="scissors":
       return "Rock Smashes scissors! You win!"
     else: 
       return "paper covers rock! You lose."
    elif player == "paper":
     if computer =="rock":
       return "Paper covers rock! You win!"
     else: 
       return "Scissors cuts paper! You lose."
    elif player == "scissors":
     if computer =="paper":
       return "Scissors cuts paper! You win!"
     else: 
       return "Rock breaks Scissors! You lose."
     
choices = get_choices()
result = check_win(choices["player"],choices["computer"])
print(result)
    
    
    