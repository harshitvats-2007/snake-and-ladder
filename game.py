import random
import time
def play_game():
    snake = {16:6,47:26,49:11,56:53,62:19,64:60,87:24,93:73,95:75, 98:78}
    ladder = {1:38,4:14,9:31,21:42,28:84,36:44,51:67,71:91,80:100}
    player_position = 0
    rolls = 0
    print ("welcome to snake and ladder game ")
    while player_position <100:
        input("press enter to roll the dice...")
        dice_roll=random.randint(1,6)
        rolls=rolls+1   
        print(f"Your no. is {dice_roll}!")
        player_position=player_position+dice_roll

        if player_position > 100:
            print("the no. is too high you need to roll exact no to reach 100")
            player_position -= dice_roll
        print (f"you moved to square {player_position}")
        
        if player_position in ladder:
            print("you found a ladder climbing up....")
            player_position = ladder[player_position]
            print(f"now you are on square{player_position}")
        elif player_position in snake:
            print("Snake bites you going down.... ")
            player_position = snake[player_position]
            print(f"now you are on square{player_position}")
        print ("-"*30)
        time.sleep(0.5)

    print("congratulations! you won the game in {rolls}rolls!")
play_game()
