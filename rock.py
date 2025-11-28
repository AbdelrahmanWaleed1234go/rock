from streamlit import *
import random

title("rock paper scissors game")


choices = ["rock","paper","scissors"]
random_choice = random.choice(choices)

write("Welcome in rock paper scissors game")

user_choice = text_input("Enter your choice: rock or paper or scissors")

if user_choice:

    if user_choice not in choices:
        write(f"Your choise not in the list")
    
    if user_choice == random_choice:
        write("tia!")

    elif (user_choice == 'rock' and random_choice == 'scissor') or \
    (user_choice == 'paper' and random_choice == 'rock') or \
    (user_choice == 'scissor' and random_choice == 'paper'):
        write("You win!")

    else:
        write("You lose!") 

