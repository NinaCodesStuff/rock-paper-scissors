import random

options = ("Rock", "Paper", "Scissors")
comp_choice = random.choice(options)
is_playing = True

print()
print("-----------------WELCOME TO ROCK, PAPER, SCISSORS-----------------")
print()


def start_game():
    while is_playing:
        player_choice = input("Do you choose Rock, Paper, or Scissors? Enter (Rock/Paper/Scissors): ")
        if player_choice not in options:
            print("You must make a valid choice!")
            continue

        print(f"Player chose {player_choice} and Computer chose {comp_choice}.")

        if player_choice == comp_choice:
            print("It's a draw!")

        elif (player_choice == "Rock" and comp_choice == "Scissors") or \
        (player_choice == "Paper" and comp_choice == "Rock") or \
        (player_choice == "Scissors" and comp_choice == "Paper"):
            print("You win!")
        else:
            print("You lose!")

        restart_game = input("Would you like to play again? Enter Y/N: ")
        if restart_game == "N":
            print("Thanks for playing! Hope you had fun.")
            break

        elif restart_game != "Y" and restart_game != "N":
            while True:
                print("You must make a valid choice!")
                restart_game = input("Would you like to play again? Enter Y/N: ")
                if restart_game == "Y" or restart_game == "N":
                    break
start_game()