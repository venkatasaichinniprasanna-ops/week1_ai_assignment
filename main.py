import json
import random
from datetime import datetime

# Read data from JSON file
with open("tips.json", "r") as file:
    data = json.load(file)

# Ask user name
name = input("Enter your name: ")

# Greeting
print("\nHello", name)
print("Welcome to Smart Student Assistant!")

while True:

    print("\n----- MENU -----")
    print("1. Generate Study Tip")
    print("2. Generate Motivation Quote")
    print("3. Display Current Date & Time")
    print("4. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":

        tip = random.choice(data["study_tips"])
        print("\nStudy Tip:")
        print(tip)

        with open("output.txt", "a") as file:
            file.write(tip + "\n")

    elif choice == "2":

        quote = random.choice(data["motivation_quotes"])
        print("\nMotivation Quote:")
        print(quote)

        with open("output.txt", "a") as file:
            file.write(quote + "\n")

    elif choice == "3":

        current_time = datetime.now()
        print("\nCurrent Date & Time:")
        print(current_time)

        with open("output.txt", "a") as file:
            file.write(str(current_time) + "\n")

    elif choice == "4":
        print("Thank you!")
        break

    else:
        print("Invalid Choice")