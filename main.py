from models import *
from os import system

habman = Habit_manager()

message = ""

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
    print(f"{habman.user_name}, day {habman.get_day()}\n", 
          message,
         "\n1. Habits\n" \
           "2. New day\n" \
           "3. Save\n" \
           "4. Quit\n")
    message = ""
    choice = input("")

    if choice == "1":
        while True:
            system("cls")
            print(f"{habman.user_name}, day {habman.get_day()}\n",
                  message,
                 "\n1. One time habits\n" \
                   "2. Daily habits\n" \
                   "3. Weekly habits\n" \
                   "4. New day\n" \
                   "5. Save\n" \
                   "6. Go back\n")
            message = ""
            choice = input("")

            if choice == "1" or choice == "2" or choice == "3":
                if choice == "1":
                    habit_type = "one_time"
                elif choice == "2":
                    habit_type = "daily"
                else:
                    habit_type = "weekly"

                while True:
                    system("cls")
                    print(f"{habman.user_name}, day {habman.get_day()}\n",
                          message)
                    message = ""
                    if len(habman.get_habits()[habit_type]) > 0:
                        for habit in habman.get_habits()[habit_type]:
                            print(habit.name)
                            try:
                                print(f"-Streak: {habit.get_streak()}")
                            except AttributeError:
                                pass
                            if habit.completed:
                                print("-Completed\n")
                            else:
                                print("-Not completed\n")
                    else:
                        print("You currently dont have any habits of this type\n")
                    print("1. Complete habit\n" \
                          "2. New habit\n" \
                          "3. Delete habit\n" \
                          "4. New day\n" \
                          "5. Save\n" \
                          "6. Go back\n")
                    choice = input("")

                    if choice == "1":
                        while len(habman.get_habits()[habit_type]) > 0:
                            system("cls")
                            print(f"{habman.user_name}, day {habman.get_day()}\n",
                                  message)
                            message = ""
                            for nr, habit in enumerate(habman.get_habits()[habit_type]):
                                print(f"{nr + 1}. {habit.name}")
                                try:
                                    print(f"-Streak: {habit.get_streak()}")
                                except AttributeError:
                                    pass
                                if habit.completed:
                                    print("-Completed\n")
                                else:
                                    print("-Not completed\n")
                            print(f"{nr + 2}. New day\n" \
                                  f"{nr + 3}. Save\n" \
                                  f"{nr + 4}. Go back")
                            try:
                                choice = int(input(""))
                            except ValueError:
                                continue
                            try:
                                habman.get_habits()[habit_type][choice - 1].completed = True
                            except IndexError:
                                if choice == nr + 2:
                                    habman.new_day()

                                elif choice == nr + 3:
                                    habman.save()
                                    message = "Saved"

                                elif choice == nr + 4:
                                    break
                        else:
                            message = "You have no habits of this type to complete"

                    elif choice == "2":
                        system("cls")
                        print(f"{habman.user_name}, day {habman.get_day}\n")
                        print("Name your new habit.")
                        habman.new_habit(habit_type, input(""))

                    elif choice == "3":
                        while len(habman.get_habits()[habit_type]) > 0:
                            system("cls")
                            print(f"{habman.user_name}, day {habman.get_day()}\n",
                                  message)
                            message = ""
                            for nr, habit in enumerate(habman.get_habits()[habit_type]):
                                print(f"{nr + 1}. {habit.name}")
                                try:
                                    print(f"-Streak: {habit.get_streak()}")
                                except AttributeError:
                                    pass
                                if habit.completed:
                                    print("-Completed\n")
                                else:
                                    print("-Not completed\n")
                            print(f"{nr + 2}. New day\n" \
                                  f"{nr + 3}. Save\n" \
                                  f"{nr + 4}. Go back")
                            try:
                                choice = int(input(""))
                            except ValueError:
                                continue
                            try:
                                habman.delete_habit(habit_type, choice - 1)
                            except IndexError:
                                if choice == nr + 2:
                                    habman.new_day()

                                elif choice == nr + 3:
                                    habman.save()
                                    message = "Saved"

                                elif choice == nr + 4:
                                    break

                    elif choice == "4":
                        habman.new_day()

                    elif choice == "5":
                        habman.save()
                        message = "Saved"

                    elif choice == "6":
                        break

            elif choice == "4":
                habman.new_day()

            elif choice == "5":
                habman.save()
                message = "Saved"

            elif choice == "6":
                break

    elif choice == "2":
        habman.new_day()

    elif choice == "3":
        habman.save()
        message = "Saved"

    elif choice == "4":
        print("Are you sure you want to quit?\n" \
              "unsaved progress will be lost")
        choice = input("(Y/N) ")
        if choice.lower() == "y":
            break