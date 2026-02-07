from config import Player
from config import Inventory
from config import Items
from fight import *
from shop import *

import random

def main():
    print("Welcome to the Adventure Game!")
    player_name = input("Enter your character's name: ")
    Player['name'] = player_name

    while True:
        print("\nMain Menu:")
        print("1. Fight")
        print("2. Shop")
        print("3. View Stats")
        print("4. Exit Game")
        choice = input("Choose an option: ")

        if choice == '1':
            fight(Player)
        elif choice == '2':
            shop(Player)
        elif choice == '3':
            print(f"Name: {Player['name']}")
            print(f"Level: {Player['level']}")
            print(f"Health: {Player['health']}")
            print(f"Strength: {Player['strength']}")
            print(f"Stamina: {Player['stamina']}")
            print(f"Defense: {Player['defense']}")
            print(f"Gold: {Player['gold']}")
        elif choice == '4':
            print("Thanks for playing!")
            break
        else:
            print("Invalid choice. Please try again.")
if __name__ == "__main__":
    main()