import random

easy_words = ["apple", "money", "train", "tiger", "india"]
medium_words = ["python", "monkey", "bottle", "laptop", "planet"]
hard_words = ["umbrella", "diamond", "computer", "elephant", "mountain"]

print("Welcome to password guessing game:")
print("Choose a difficulty level: easy, medium, hard")

level = input().lower()

if level == "easy":
    secret = random.choice(easy_words)
elif level == "medium":
    secret = random.choice(medium_words)
elif level == "hard":
    secret = random.choice(hard_words)
else:
    print("Invalid choice: Defaulting to easy level")
    secret = random.choice(easy_words)

attempts = 0
print("\nGuess the secret password:")

while True:
    guess = input("Enter the guess: ").lower()
    attempts += 1

    if guess == secret:
        print(f"Congratulations, you guessed it in {attempts} attempts!")
        break

    hint = ""
    for i in range(len(secret)):
        if i < len(guess) and guess[i] == secret[i]:
            hint += guess[i]
        else:
            hint += "_"
    print("Hint:", hint)

print("Game Over")
