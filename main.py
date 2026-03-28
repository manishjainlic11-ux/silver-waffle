import random

while True:
    user_action = input("Enter a choice(rock , paper , scissors): ")
    possible_actions = [ "rock", "paper", "scissors"]
    computer_action = random.choice(possible_actions)
    print(f"\n You chose {user_action}, computer chose {computer_action}.\n")

    if user_action == computer_action:
        print(f"Both players selected {user_action}; it's a tie!")
    elif user_action == "rock":
        if computer_action== " scissors":
            print("Rock crushes scissors! You WIN!")
        else:
            print("Paper covers rock! You LOSE!")
    elif user_action == "paper":
        if computer_action== "rock":
            print("Paper covers rock! You WIN!")
    elif user_action== "scissors":
        if computer_action == "paper":
            print("Scissor cuts paper! You WIN!")
        else:
            print("Rock smashes scissors! You LOSE!")
    
    play_again = input("play again? (yes/no)")
    if play_again != "yes":
       break