# Rock Paper Scissors Game
import random

def get_computer_choice():
    """Randomly select computer's choice."""
    choices = ["rock", "paper", "scissors"]
    return random.choice(choices)

def determine_winner(user_choice, computer_choice):
    """Determine the winner based on game rules."""
    if user_choice == computer_choice:
        return "It's a tie!"
    elif (user_choice == "rock" and computer_choice == "scissors") or \
         (user_choice == "scissors" and computer_choice == "paper") or \
         (user_choice == "paper" and computer_choice == "rock"):
        return "You win!"
    else:
        return "Computer wins!"

def play_game():
    """Main game loop."""
    print("=" * 40)
    print("   Welcome to Rock, Paper, Scissors!")
    print("=" * 40)

    while True:
        print("\nChoices: Rock | Paper | Scissors")
        user_choice = input("Enter your choice (rock/paper/scissors): ").strip().lower()

        # Validate input
        if user_choice not in ["rock", "paper", "scissors"]:
            print("Invalid choice! Please enter rock, paper, or scissors.")
            continue

        computer_choice = get_computer_choice()
        print(f"Computer chose: {computer_choice}")

        result = determine_winner(user_choice, computer_choice)
        print(result)

        # Ask to play again
        play_again = input("\nPlay again? (yes/no): ").strip().lower()
        if play_again != "yes":
            print("Thanks for playing! Goodbye.")
            break

play_game()
