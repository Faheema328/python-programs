# Mini-Project: Guessing Game

import random

def guess_game():
    lucky_num=random.randint(1,50) # 1 and 50 are exclusive

    while(True):
        user_num=int(input("Guess a number b/n 1 and 50:"))

        if(user_num == lucky_num):
            print("You won the game. Congratulations!")
            break
        elif(user_num < lucky_num):
            print("The number you guessed is lower than the lucky number")
            print("Please try again!")
        else:
            print("The number you guessed is higher than the lucky number")
            print("Please try again!")

    print("Thank you so much for playing the game!")

guess_game();
