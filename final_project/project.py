import csv
import os


def main():
    # Starts the pygame Wordle game from game.py
    # Imported here so that the tests do not open the game window
    import game
    game.main()


def is_valid_word(guess, valid_words):
    # Checks that the guess is in the list of valid words, ignoring capitals
    return guess.upper() in valid_words


def load_words(filename):
    # Reads one word per row from a file in the data folder and returns the words in capitals
    with open(os.path.join("data", filename), newline="") as input_file:
        return [row[0].upper() for row in csv.reader(input_file) if row]


def remaining_candidates(words, absent_letters):
    # Counts the words that do not contain any of the absent letters
    return sum(1 for w in words if not any(c in w for c in absent_letters))


if __name__ == "__main__":
    main()