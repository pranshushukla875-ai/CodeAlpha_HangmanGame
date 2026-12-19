"""CodeAlpha Task 1: Hangman Game (text-based)"""
import random

WORDS = ["python", "program", "variable", "function", "keyboard"]
MAX_WRONG = 6


def display_word(word, guessed):
    """Show the word with underscores for letters not yet guessed"""
    return " ".join(letter if letter in guessed else "_" for letter in word)


def play_round():
    """Play one round. Returns True if the player won."""
    word = random.choice(WORDS)
    guessed = set()
    wrong = 0

    while wrong < MAX_WRONG:
        print("\nWord:", display_word(word, guessed))
        print("Wrong guesses left:", MAX_WRONG - wrong)
        print("Letters guessed:", " ".join(sorted(guessed)) or "none")

        guess = input("Guess a letter: ").strip().lower()

        if len(guess) != 1:
            print("Please enter a single letter.")
            continue
        if not guess.isalpha():
            print("Please enter only letter(a to z).")
            continue
        if guess in guessed:
            print("You already guessed that letter.")
            continue

        guessed.add(guess)

        if guess in word:
            print("Good guess")
            if all(letter in guessed for letter in word):
                print("\nYou won The word was: ", word)
                return True
        else:
            wrong += 1
            print("Wrong guess")

    print("\nGame over The word was: ", word)
    return False


def main():
    print("=== HANGMAN ===")
    print("Guess the word one letter at a time. You get 6 wrong guesses.")
    while True:
        play_round()
        again = input("\nPlay again?? (y/n): ").strip().lower()
        if again != "y":
            print("Thanks for playing")
            break


if __name__ == "__main__":
    main()