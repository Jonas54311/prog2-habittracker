from models import *
from os import system

habman = Habit_manager()

if not habman.load():
    print("Welcome new user")
    habman.user_name = input("What is your name? ")
    habman.save()

print("              __    _____\n" \
      "|   |   /\\   |  \\ |   |\n" \
      "|---|  /__\\  |--< |   |\n" \
      "|   | /    \\ |__/ |   |\n" \
      "                                __   ___  __\n" \
      "  /\\  /\\     /\\   |\\  |   /\\   /    |    |  \\\n" \
      " /  \\/  \\   /__\\  | \\ |  /__\\ |  -- |--  |--<\n" \
      "/        \\ /    \\ |  \\| /    \\ \\__/ |___ |   \\\n" \
      f"")
input("Press [ENTER] to continue")

while True:
    system("cls")
    print("\n" \
          "1. Habits\n" \
          "2. Save\n" \
          "3. Quit")
    choice = input("")

    if choice == "1":
        pass

    elif choice == "2":
        habman.save()

    elif choice == "3":
        print("Are you sure you want to quit?\n" \
              "unsaved progress will be lost")
        choice = input("(Y/N) ")
        if choice.lower() == "y":
            break