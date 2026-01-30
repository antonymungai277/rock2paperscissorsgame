import random
#rules of the game
print("welcome to rock paper scissors game, the rules are \n" +
     "1. rock beats scissors \n"  +
     "2. scissors beats paper\n" +
     "3. paper beats rock")
while True:
    # getting the user input
    player_choice = int(input("1 for rock, 2 for scissors, 3 for paper: "))
    while (player_choice < 1 or player_choice > 3 or not isinstance(player_choice, int)):
        print("invalid input, please choose a number between 1 and 3")
        player_choice = int(input("1 for rock, 2 for scissors, 3 for paper: "))
    
    if player_choice == 1:
        result = "rock"
    elif player_choice == 2:
        result = "scissors"
    elif player_choice == 3:
        result = "paper"

#getting the computer choice.
    comp_choice = random.randint(1,3)
    print(f"the computer choice is {comp_choice}  ")
    if comp_choice == 1:
        result = "rock"
    elif comp_choice == 2:
        result = "scissors"
    elif comp_choice == 3:
        result = "paper"

    #getting the winner
    if player_choice == comp_choice:
        print("DRAW")
    elif (player_choice == 1 and comp_choice == 2) or (player_choice == 2 and comp_choice == 3) or (player_choice == 3 and comp_choice == 1):
        print("YOU WIN")
        
    else:
        print("COMPUTER WINS")


    play_again = input("do you want to play again? (y/n): ")
    if play_again.lower() != 'y':
        break   
        