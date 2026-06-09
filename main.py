import random


options = ["rock", "paper", "scissors"]

player_score = 0
pc_score = 0
round_number = 1
keep_playing = True

while keep_playing == True:

    #Choices
    player = input("Choose between: \nrock, \npaper, \nscissors: \n\n").strip().lower()
    pc_opt = random.choice(options)

    #Base Cases
    if player not in options:
        print("\nThat is not a valid option.\n")
        continue

    #Possible Outcomes
    elif player == pc_opt:
        player_score += 1
        pc_score += 1
        print(f"\nPlayer: {player} vs Opponent: {pc_opt}, it's a tie. +1 point to both players.")

    elif player == "paper" and pc_opt == "rock":
        player_score += 3
        print(f"\nPlayer: {player} vs Opponent: {pc_opt}, you won. +3 points to your score.")

    elif player == "scissors" and pc_opt == "paper":
        player_score += 3
        print(f"\nPlayer: {player} vs Opponent: {pc_opt}, you won. +3 points to your score.")

    elif player == "rock" and pc_opt == "scissors":
        player_score += 3
        print(f"\nPlayer: {player} vs Opponent: {pc_opt}, you won. +3 points to your score.")

    else:
        player_score -= 1
        pc_score += 3
        print("\nYou lost. Your score has been reduced by one point.")

    print(f"\nScore: \nPlayer: {player_score}, Opponent: {pc_score}")

    keep_going = input("\nDo you want to keep playing? (y/n): \n").lower().strip()
    if keep_going != "y" and keep_going != "n":
        print("That is not a valid option.")
        continue

    elif keep_going == "n":
        print(f"Thanks for playing! Your final score was: {player_score}")
        keep_playing = False

    else:
        round_number += 1
        print(f"\nRound: {round_number}")
        continue