# Number Guessing Game
import random

def play_game():
    """Main game function."""
    print("=" * 40)
    print("      Number Guessing Game")
    print("=" * 40)

    while True:
        # Generate a random number between 1 and 100
        secret_number = random.randint(1, 100)
        attempts = 0

        print("\nI have selected a number between 1 and 100.")

        while True:
            try:
                guess = int(input("Guess a number between 1 and 100: "))
            except ValueError:
                print("Please enter a valid number.")
                continue

            attempts += 1

            if guess < secret_number:
                print("Too low!")
                print("Guess again: ", end="")
            elif guess > secret_number:
                print("Too high!")
                print("Guess again: ", end="")
            else:
                print(f"Correct! You guessed the number in {attempts} attempt{'s' if attempts > 1 else ''}.")
                break

        # Ask to play again
        play_again = input("\nPlay again? (yes/no): ").strip().lower()
        if play_again != "yes":
            print("Thanks for playing! Goodbye.")
            break

play_game()
