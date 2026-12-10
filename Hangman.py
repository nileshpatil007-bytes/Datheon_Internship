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
    "policy",
    "number",
    "such",
    "please",
    "available",
    "copyright",
    "support",
    "message",
    "after",
    "best",
    "software",
    "then",
    "jan",
    "read",
    "group",
    "need",
    "many",
    "user",
    "said",
    "de",
    "does",
    "set",
    "under",
    "general",
    "research",
    "university",
    "january",
    "mail",
    "full",
    "map",
    "reviews",
    "program",
    "life",
    "know",
    "games",
    "way",
    "days",
    "management",
    "p",
    "part",
    "could",
    "great",
    "united",
    "hotel",
    "real",
    "f",
    "item",
    "international",
    "center",
    "ebay",
    "must",
    "store",
    "travel",
    "comments",
    "made",
    "development",
    "report",
    "off",
    "member",
    "details",
    "line",
    "terms",
    "before",
    "hotels",
    "good",
    "video",
    "well",
    "Home",
    "Health",
    "Is",
    "Wealth",
    "Best",
    "Offer",
    "Letter",
    "Of",
    "Recomendation",
]

GALLOWS = [
    r"""
      +---+
      |   |
          |
          |
          |
          |
    =========""",
    r"""
      +---+
      |   |
      O   |
          |
          |
          |
    =========""",
    r"""
      +---+
      |   |
      O   |
      |   |
          |
          |
    =========""",
    r"""
      +---+
      |   |
      O   |
     /|   |
          |
          |
    =========""",
    r"""
      +---+
      |   |
      O   |
     /|\  |
          |
          |
    =========""",
    r"""
      +---+
      |   |
      O   |
     /|\  |
     /    |
          |
    =========""",
    r"""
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


def choose_hints(word):
    """Choose about one third of the word's distinct letters as hints."""
    unique_letters = list(dict.fromkeys(word))
    hint_count = min(len(unique_letters), max(1, (len(word) + 2) // 3))
    return set(random.sample(unique_letters, hint_count))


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


def display_state(word, revealed_letters, hint_letters, wrong_guesses):
    """Display the current gallows, masked word, and remaining attempts."""
    print(GALLOWS[len(wrong_guesses)])
    print(f"\nWord: {mask_word(word, revealed_letters)}")
    print(f"Hints revealed: {' '.join(sorted(letter.upper() for letter in hint_letters))}")
    guessed_letters = (revealed_letters - hint_letters) | wrong_guesses
    print(f"Guessed letters: {' '.join(sorted(letter.upper() for letter in guessed_letters)) or '-'}")
    print(f"Attempts left: {MAX_ATTEMPTS - len(wrong_guesses)}")


def display_result(word, won):
    """Display a clear, consistent victory or defeat screen."""
    if won:
        title = "VICTORY🥳🎉"
        message = "Hurray!✨ You guessed the word!"
        symbol = "*"
    else:
        title = "DEFEAT😞"
        message = "The word got you this time."
        symbol = "-"

    width = max(34, len(title), len(message), len(word) + 17)
    border = symbol * width

    print("\n")
    print(border)
    print(f"{title:^{width}}")
    print(border)
    print(f"{message:^{width}}")
    print(f"{('WORD: ' + word.upper()) :^{width}}")
    print(border)


def play_round():
    """Play one round, returning True if the player wins."""
    word = choose_word().lower()
    hint_letters = choose_hints(word)
    revealed_letters = hint_letters.copy()
    wrong_guesses = set()

    print("\n=== HANGMAN ===")
    print(f"The word has {len(word)} letters. You have {MAX_ATTEMPTS} wrong guesses.")
    display_state(word, revealed_letters, hint_letters, wrong_guesses)

    while len(wrong_guesses) < MAX_ATTEMPTS and not set(word) <= revealed_letters:
        guess = get_guess(revealed_letters | wrong_guesses)
        if guess in word:
            revealed_letters.add(guess)
            print(f"Good guess🤩: {guess.upper()} is in the word.")
        else:
            wrong_guesses.add(guess)
            print(f"Sorry🙄, {guess.upper()} is not in the word.")
        display_state(word, revealed_letters, hint_letters, wrong_guesses)

    if set(word) <= revealed_letters:
        display_result(word, won=True)
        return True

    display_result(word, won=False)
    return False


def main():
    """Run rounds until the player chooses to stop."""
    while True:
        play_round()
        answer = input("\nPlay again? (y/n): ").strip().lower()
        if answer not in ("y", "yes"):
            print("Thanks for playing!🙏🏻")
            break


if __name__ == "__main__":
    main()