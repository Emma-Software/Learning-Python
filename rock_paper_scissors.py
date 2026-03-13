import random

print("-------------------------------------------------")
print("Let's a game of rock-paper-scissors with Elise 😁")
print("-------------------------------------------------")

choices = ("rock","paper","scissors")

elise = random.choice(choices)
playing = True

while playing:
    player_input = input("Enter your choice(rock, paper or scissors): ")

    print(f"Your choice: {player_input}")
    print(f"Elise choice: {elise}")

    if player_input == "rock" and elise == "scissors":
        print("You escape 😑!")
    elif player_input == "paper" and elise == "rock":
        print("You escape 😑!")
    elif player_input == "scissors" and elise == "paper":
        print("You escape 😑!")
    elif player_input == elise:
        print("TIE!!!!")    
    else:
        print("You lose, you be yam 😌!") 

    playing = False


    again = input("Do you want to play again? (Y/N): ")

    if again == "N":
        print("Get out 😒!")
    else:
        print("Sharp!")

    playing = True       
    