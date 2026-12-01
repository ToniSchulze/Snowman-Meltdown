import ascii_art
import random

# List of secret words
WORDS = ["python", "git", "github", "snowman", "meltdown"]

def get_random_word():
    """Selects a random word from the list."""
    return WORDS[random.randint(0, len(WORDS) - 1)]


def display_game_state(mistakes, secret_word, guessed_letters):
    # Show Snowman Stage depend on mistakes
    print(ascii_art.STAGES[mistakes])
    # Build a display version of the secret word.
    display_word = ""
    for letter in secret_word:
        if letter in guessed_letters:
            display_word += letter + " "
        else:
            display_word += "_ "
            # Erhöhe die Fehleranzahl, wenn das Rateergebnis falsch ist.
            mistakes += 1
    print("Word: ", display_word)
    print("\n")
    # optimizing Clearer Display
    return mistakes

def play_game():
    secret_word = get_random_word()
    guessed_letters = []
    mistakes = 0
    print("Welcome to Snowman Meltdown!")
    display_game_state(mistakes, secret_word, guessed_letters)

    while mistakes < 4:
        stage_mistakes = display_game_state(mistakes, secret_word, guessed_letters)
        guess = input("Guess a letter: ").lower()
        if len(guess) == 1:
            print("You guessed:", guess)
        if len(guess) != 1:
            print("Only a single alphabetical character is accepted.")
            break
        # Aktualisiere die Liste der geratenen Buchstaben.
        guessed_letters.append(guess)
        display_game_state(mistakes, secret_word, guessed_letters)
    print(f"GameOver The word was: {secret_word}")
    new_game = input("Play again ? Y for Yes N for No")
    if new_game == "Y":
        play_game()
    else:
        print("Bye")
