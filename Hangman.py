"""A terminal Hangman game with six incorrect guesses."""

import random

MAX_ATTEMPTS = 6
WORDS = [
    "Python",
    "Information",
    "Which",
    "Contact",
    "Buisness",
    "The",
    "Online",
    "Services",
    "These",
    "Place",
    "Beautiful",
    "House",
    "Office",
    "Datheon",
    "Internship",
    "Hybrid",
    "Work",
    "From",
    "Home",
    "Health",
    "Is",
    "Wealth",
    "Best",
    "Offer",
    "Letter",
    "Of",
    "Recomendation"
]

GALLOWS = [
    """
      +---+
      |   |
          |
          |
          |
          |
    =========""",
    """
      +---+
      |   |
      O   |
          |
          |
          |
    =========""",
    """
      +---+
      |   |
      O   |
      |   |
          |
          |
    =========""",
    """
      +---+
      |   |
      O   |
     /|   |
          |
          |
    =========""",
    """
      +---+
      |   |
      O   |
     /|\  |
          |
          |
    =========""",
    """
      +---+
      |   |
      O   |
     /|\  |
     /    |
          |
    =========""",
    """
      +---+
      |   |
      O   |
     /|\  |
     / \  |
          |
    =========""",
]


def choose_word():
    """Choose a secret word at random."""
    return random.choice(WORDS)


def mask_word(word, correct_guesses):
    """Show guessed letters and mask the rest of the word."""
    return " ".join(
        letter.upper() if letter in correct_guesses else "_"
        for letter in word
    )


def get_guess(guessed_letters):
    """Read one new alphabetic letter from the player."""
    while True:
        guess = input("Guess a letter: ").strip().lower()
        if len(guess) != 1 or not guess.isalpha():
            print("Please enter a single letter.")
        elif guess in guessed_letters:
            print("You already guessed that letter. Try another.")
        else:
            return guess


def display_state(word, correct_guesses, wrong_guesses):
    """Display the current gallows, masked word, and remaining attempts."""
    print(GALLOWS[len(wrong_guesses)])
    print(f"\nWord: {mask_word(word, correct_guesses)}")
    guessed_letters = correct_guesses | wrong_guesses
    print(f"Guessed letters: {' '.join(sorted(letter.upper() for letter in guessed_letters)) or '-'}")
    print(f"Attempts left: {MAX_ATTEMPTS - len(wrong_guesses)}")


def play_round():
    """Play one round, returning True if the player wins."""
    word = choose_word()
    correct_guesses = set()
    wrong_guesses = set()

    print("\n=== HANGMAN ===")
    print(f"The word has {len(word)} letters. You have {MAX_ATTEMPTS} wrong guesses.")
    display_state(word, correct_guesses, wrong_guesses)

    while len(wrong_guesses) < MAX_ATTEMPTS and not set(word) <= correct_guesses:
        guess = get_guess(correct_guesses | wrong_guesses)
        if guess in word:
            correct_guesses.add(guess)
            print(f"Good guess: {guess.upper()} is in the word.")
        else:
            wrong_guesses.add(guess)
            print(f"Sorry, {guess.upper()} is not in the word.")
        display_state(word, correct_guesses, wrong_guesses)

    if set(word) <= correct_guesses:
        print(f"\nYou won! The word was {word.upper()}.")
        return True

    print(f"\nYou lost. The word was {word.upper()}.")
    return False


def main():
    """Run rounds until the player chooses to stop."""
    while True:
        play_round()
        answer = input("\nPlay again? (y/n): ").strip().lower()
        if answer not in ("y", "yes"):
            print("Thanks for playing!")
            break


if __name__ == "__main__":
    main()