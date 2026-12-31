import random

marvel_character = [
    "Ironman",
    "Doom",
    "Thor",
    "HUlk",
    "CaptainAmerica",
    "Hawkeye",
    "BlackWidow",
    "Wanda",
    "Strange",
    "Spiderman",
]

STAGES = [
    """
           +---+
           |   |
               |
               |
               |
               |
        =========
        """,
    """
            +---+
            |   |
            O   |
                |
                |
                |
        ==========
            """,
    """
            +---+
            |   |
            O   |
            |   |
                |
                |
        ==========
    """,
    """
           +---+
           |   |
           O   |
          /|   |
               |
               |
        =========
        """,
    """
           +---+
           |   |
           O   |
          /|\  |
               |
               |
        =========
        """,
    """
           +---+
           |   |
           O   |
          /|\  |
          /    |
               |
        =========
        """,
    """
           +---+
           |   |
           O   |
          /|\  |
          / \  |
               |
        =========
        """,
]


def display_word(word: str, guessed_letters: set[str]) -> str:
    return " ".join(
        letter if (not letter.isalpha() or letter.lower() in guessed_letters) else "_"
        for letter in word
    )


def play_round() -> None:
    word = random.choice(marvel_character)
    target_letters = {ch.lower() for ch in word if ch.isalpha()}
    guessed_letters: set[str] = set()
    wrong_guesses = 0
    max_wrong = len(STAGES) - 1

    print("\n=== HANGMAN ===")

    while wrong_guesses < max_wrong:
        print(STAGES[wrong_guesses])
        print(f"Word:       {display_word(word, guessed_letters)}")
        print(f"Guessed:    {' '.join(sorted(guessed_letters)) or 'none'}")
        print(f"Lives:      {max_wrong - wrong_guesses}")

        guess = input("\nGuess a letter: ").strip().lower()

        if len(guess) != 1 or not guess.isalpha():
            print("Please enter a single letter.")
            continue

        if guess in guessed_letters:
            print(f"You already guessed '{guess}'. Try another letter.")
            continue

        guessed_letters.add(guess)

        if guess in target_letters:
            print(f"Nice! '{guess}' is in the word.")
        else:
            wrong_guesses += 1
            print(f"Nope, '{guess}' is not in the word.")

        if target_letters <= guessed_letters:
            print(f"\nWOW! You won! The word was: {word}")
            return

    print(STAGES[wrong_guesses])
    print(f"\nGame over! The word was: {word}")


def main() -> None:
    while True:
        play_round()
        again = input("\nDo you want to play again (Yes/No): ").strip().lower()
        if again != "yes":
            print("Thanks for playing!")
            break


if __name__ == "__main__":
    main()