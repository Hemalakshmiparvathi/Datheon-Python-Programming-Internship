import random

# ASCII Hangman stages
HANGMAN_PICS = [
    """
     +---+
         |
         |
         |
        ===
    """,
    """
     +---+
     O   |
         |
         |
        ===
    """,
    """
     +---+
     O   |
     |   |
         |
        ===
    """,
    """
     +---+
     O   |
    /|   |
         |
        ===
    """,
    """
     +---+
     O   |
    /|\\  |
         |
        ===
    """,
    """
     +---+
     O   |
    /|\\  |
    /    |
        ===
    """,
    """
     +---+
     O   |
    /|\\  |
    / \\  |
        ===
    """
]


# Load words from file
def load_words():
    try:
        with open("words.txt", "r") as file:
            words = [
                word.strip().lower()
                for word in file
                if word.strip().isalpha()
            ]

        if not words:
            raise ValueError("Word list is empty")

        return words

    except (FileNotFoundError, ValueError):
        print("Using default word list...")
        return ["python", "computer", "college",
                "programming", "student"]


# Main game
def play_game():

    words = load_words()
    secret_word = random.choice(words)

    guessed_letters = set()
    wrong_guesses = 0
    max_attempts = 6

    print("\n===== HANGMAN WORD GUESSING GAME =====")

    while wrong_guesses < max_attempts:

        display_word = ""

        for letter in secret_word:
            if letter in guessed_letters:
                display_word += letter + " "
            else:
                display_word += "_ "

        print("\nWord:", display_word)
        print("Wrong attempts:", wrong_guesses)
        print(HANGMAN_PICS[wrong_guesses])

        # Victory condition
        if all(letter in guessed_letters
               for letter in secret_word):
            print("Congratulations! You Won!")
            print("Secret word:", secret_word)
            return

        guess = input("Guess a letter: ").lower().strip()

        # Validate input
        if len(guess) != 1 or not guess.isalpha():
            print("Please enter only one alphabet letter.")
            continue

        # Check duplicate guesses
        if guess in guessed_letters:
            print("You already guessed this letter!")
            continue

        guessed_letters.add(guess)

        # Check correct or wrong guess
        if guess in secret_word:
            print("Correct guess!")
        else:
            wrong_guesses += 1
            print("Wrong guess!")

    print(HANGMAN_PICS[wrong_guesses])
    print("\nGAME OVER!")
    print("The correct word was:", secret_word)


# Run the game
if __name__ == "__main__":
    play_game()