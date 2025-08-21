import os

# Stages of drawing the hangman (5 wrong guesses)
# Each part represents one wrong guess.
hangman_stages = [
    """
     
     
     
     
     
    """,
    """
      O
     
     
     
     
    """,
    """
      O
      |
     
    """,
    """
      O
     /|
     
     
     
    """,
    """
      O
     /|\
     
     
     
    """,
    """
      O
     /|\
     / \
     
    """
]

def play_game():
    """
    Main function for the guessing game.
    """
    
    # The first player enters the secret word
    secret_word = input("Enter the secret word (another person should guess it): ").lower()
    
    # Clear the terminal screen to hide the secret word
    os.system('cls' if os.name == 'nt' else 'clear')

    wrong_guesses = 0
    available_guesses = len(hangman_stages) - 1

    print("Welcome to the Word Guessing Game!")
    print(f"You must guess the entire word. You have {available_guesses} attempts.")

    while wrong_guesses < available_guesses:
        # Display the current drawing stage
        print(hangman_stages[wrong_guesses])
        print("-" * 30)

        guess = input("Guess the word: ").lower()
        
        if guess == secret_word:
            print("\nCongratulations! The word you entered is correct.")
            print(f"The secret word was: {secret_word}")
            return # End the game on success

        else:
            wrong_guesses += 1
            remaining_guesses = available_guesses - wrong_guesses
            print(f"Unfortunately, your guess is wrong. You have {remaining_guesses} attempts remaining.")
            
    # Loss condition (if all attempts are used)
    print(hangman_stages[wrong_guesses])
    print("\nOut of attempts! You lost.")
    print(f"The secret word was: {secret_word}")

# Run the game
if __name__ == "__main__":
    while True:
        play_game()
        play_again = input("Do you want to play again? (yes/no): ").lower()
        if play_again != 'yes':
            print("Thanks for playing. Goodbye!")
            break