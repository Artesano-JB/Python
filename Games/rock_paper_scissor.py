import random



while True:
    choices = ["rock", "paper", "scissor"]

    computer = random.choice(choices)
    player = None

    while player not in choices:
        player = input("rock, paper, or scissor: ").lower() #si escribe en mayuscula lo transforma en minuscula para que no falle

        if player not in choices:
            print("Invalid input, please try again.")
            continue

    print("computer chose",computer)
    print("player chose",player)

    if computer == player:
        print("It's a tie!")
    elif player == "rock":
        if computer == "paper":
            print("You lost")
        else:
            print("You won")

    elif player == "paper":
        if computer == "scissor":
            print("You lost")
        else:
            print("You won")

    elif player == "scissor":
        if computer == "rock":
            print("You lost")
        else:
            print("You won")

    play_again = input("do you want to play again? yes/no").lower()
    if play_again == "y" or play_again == "yes":
        continue
    else:
        break

print("Thank you for playing!")