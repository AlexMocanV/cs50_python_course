# Pixel Wordle in Python

#### Video Demo:  <URL HERE>

#### Description:

A desktop version of the word-guessing game **Wordle**, written in Python with the **pygame** library. The player has six attempts to guess a hidden five-letter word. After each guess, the game colors the letters to show how close the guess was, and the on-screen keyboard tracks what has been learned so far.

The project is built with a plain keyboard-and-mouse interface, a fullscreen window, and pixel-style textures and fonts.

## Game description

Each round, the game picks one random word from a list of 2,315 possible answers. The player then types guesses. A guess is accepted only if it is exactly five letters and appears in a dictionary of 12,972 valid words.

After every guess, each letter is colored:

- **Green (correct):** the letter is in the right position.
- **Yellow (present):** the letter is in the word, but in a different position.
- **Gray (absent):** the letter does not appear in the word.

The on-screen keyboard follows the same colors, so the player can see which letters are still possible. The game ends when the player guesses the word (a win) or uses all six attempts (a loss). In the loss case, the correct word is shown.

### Extra features

- **Hard Mode:** a toggle button below the keyboard. When it is on, every new guess must reuse all the green and yellow letters found so far, the same rule used in the original game.
- **Valid words counter:** a progress bar shows how many words from the dictionary could still be the answer, based on the gray letters that have been ruled out.
- **Helpful messages:** a text box explains what happened, for example "The word is invalid", "The word should be a 5-letter word", or "Hard mode is turned ON".

## Scope

This project covers:

- A single-player game that runs on one computer, with no internet connection needed.
- One round per run of the program. When a round ends, the window stays open until the player presses ESC or closes it.
- A fixed window which is set to fullscreen. Textures and text are scaled from the window height, so the layout keeps its proportions.
- English five-letter words only.

## Controls

| Input | Action |
| --- | --- |
| **A–Z** (keyboard) | Type a letter into the current row (up to 5 letters) |
| **Backspace** or **Delete** | Remove the last letter typed |
| **Enter** | Submit the guess |
| **Left mouse click** on a letter key | Type that letter (same as the keyboard) |
| **Left mouse click** on the **Hard Mode** button | Turn Hard Mode on or off (only before the game ends) |
| **Esc** | Close the game |
| **Close window** button | Close the game |

Hard Mode can be switched on or off at any time during a round, as long as there are guesses left.

## How to run

1. Install Python 3 and pygame:

   ```
   pip install -r requirements.txt
   ```

2. Open a terminal in the `final_project` folder.
3. Run:

   ```
   python game.py
   ```

The game reads its images, fonts, and word lists from the `textures/`, `letters_textures/`, `fonts/`, and `data/` folders, so these folders must stay next to the Python files.

## Files

- **`game.py`**: The entry point. It creates the fullscreen window, picks a random answer from `valid_solutions.csv`, and runs the main loop that reads keyboard and mouse events.
- **`project.py`**: The main file for the project. `main()` starts the game. It also contains three helper functions: `is_valid_word` checks a guess against a word list, `load_words` reads a word list from the `data` folder, and `remaining_candidates` counts the words that are still possible. These helpers are separate from the game's own logic, which stays in `wordle.py`.
- **`test_project.py`**: pytest tests for the three helper functions in `project.py`.
- **`wordle.py`**: The game rules. It handles typing, deleting, and submitting guesses, checks whether a word is valid, scores each guess (green, yellow, gray), applies Hard Mode, and counts guesses.
- **`load.py`**: Drawing and asset loading. It loads the letter tiles, the keyboard, the guess grid, the buttons, the message box, and the valid-words progress bar, then draws them each frame.
- **`data/valid_words.csv`**: The 12,972 words the player is allowed to guess.
- **`data/valid_solutions.csv`**: The 2,315 words that can be chosen as the answer.
- **`letters_textures/`**: Image tiles for each letter in each state (default, selected, correct, present, absent).
- **`textures/`**: Images for the buttons, text box, and progress bar.
- **`fonts/Grand9K_Pixel.ttf`**: The pixel font used for all text.
- **`requirements.txt`**: The required libraries (`pygame` for the game, `pytest` for the tests).

## Known limitations

- File paths use Windows-style backslashes (for example `.\\data\\valid_words.csv`), so the game is written to run on Windows as it is. On macOS or Linux, the paths would need to be changed to forward slashes.
- The screen size is fixed in code at 1920 x 1080 and always starts fullscreen.
- The valid-words counter is recalculated from the word list on every frame where it is needed, so it may slow down on weaker computers.