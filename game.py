import random
print("THE GAME STARTS NOW!")
print("Welcome to the adventure game!")
    # Game logic goes here
player_name = input("Enter your character's name: ")
print(f"Hello, {player_name}! Your adventure begins now.")
    # More game logic can be added here
print("You'll be guessing numbers in three different levels.So pick your level wisely!")
level = input("Choose your level (easy, medium, hard): ").lower()
if level == "easy":
        ange=20
        number_to_guess = random.randint(1, 20)
        attempts = 5
elif level == "medium":
        ange=50
        number_to_guess = random.randint(1, 50)
        attempts = 5
elif level == "hard":
        ange=100
        number_to_guess = random.randint(1, 100)
        attempts = 5
else:
        print("Invalid level selected. Defaulting to easy.")
        number_to_guess = 5
        attempts = 5
print(f"You have chosen {level} level. You have {attempts} attempts to guess the number between 1 and {ange}.")
for attempt in range(int(attempts)):
        guess=int(input("Enter your guess: "))
        if guess < number_to_guess:
             print("Too low!")
        elif guess > number_to_guess:
            print("Too high!")
        else:
            print("Congratulations! You've guessed the number!")
            break
        if attempt == attempts - 1:
            print(f"Sorry, you've used all your attempts. The number was {number_to_guess}.")
