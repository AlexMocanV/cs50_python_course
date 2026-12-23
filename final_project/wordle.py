import pygame
import csv
import load
guesses = 0
guess = []
first_keys = True
last_keys = []

def setup():
    load.main()

def add_letter(letter):
    if len(guess) < 5:
        load.load_letter(guesses, letter)
        load.frecv[load.chr_int(letter)] += 1
        guess.append(letter)
    
def remove_letter():
    load.remove_letter(guesses)
    guess.pop()

def hard_mode_pass():
    for letter in load.letters:
        # Checking that all the letters marked with yellow or green are present in the current guess
        if load.keyboard_state[load.chr_int(letter)] == 2 or load.keyboard_state[load.chr_int(letter)] == 4:
            str_guess = str(guess)
            if str_guess.find(letter) == -1:
                return False
    return True

def keyboard_input(event, word):              
    # Pressing a letter
    if event.unicode and event.unicode.isalpha():
        if len(guess) < 5:
            key = event.unicode.upper()
            add_letter(key)
        else:
            load.instruction = "The word should have no more than 5 letters"
    # Pressing backspace / delete
    elif event.key == pygame.K_BACKSPACE or event.key == pygame.K_DELETE: 
        if len(guess) > 0 and guesses <= 5:
            remove_letter()
        elif len(guess) == 0:
            load.instruction = "There are no more letters to remove" 
        elif (guesses <= 5) == False:
            load.instruction = "Can't remove any letters, because there are no more guesses left"
            
    # Pressing enter
    elif event.key == pygame.K_RETURN: 
        if len(guess) == 5 and guesses <= 5 and word_check(guess):
            if load.hard_mode_state == 0 or (load.hard_mode_state == 1 and hard_mode_pass()):
                return word_guess(word)
            elif load.hard_mode_state == 1 and hard_mode_pass() == False:
                load.instruction = "The word must contain all the letters that are discovered, because HARD MODE is ON"
        elif len(guess) != 5:
            load.instruction = "The word should be a 5-letter word" 
        elif (guesses <= 5) == False:
            load.instruction = "There are no more guesses left"
        elif word_check(guess) == False:
            load.instruction = "The word is invalid"
    return False

def mouse_input(event):
    for letter in load.letters:
        curr_letter = load.keyboard[load.chr_int(letter)]

        # Creates a rectangle the size of the image
        img_rect = curr_letter[0].get_rect()

        # Places the rectangle in same position as the letter
        img_rect.topleft = (curr_letter[1], curr_letter[2])

        # Checks whether the mouse position is whithin the image's coordinates at the moment of clicking
        if img_rect.collidepoint(event.pos) and guesses <= 5 and len(guess) < 5:
            add_letter(letter)
        elif img_rect.collidepoint(event.pos) and (guesses <= 5) == False:
            load.instruction = "There are no more guesses left"
        elif img_rect.collidepoint(event.pos) and (len(guess) == 5) == True and guesses <= 5:
            load.instruction = "The word should be a 5-letter word"
    check_hard_mode(event)

def check_hard_mode(event):

    curr = load.hard_mode_button
    # Creates a rectangle the size of the image
    # get_rect returns a tuple = (0, 0, x, y) where x, y are the width and height of the image

    img_rect = curr[0].get_rect()
    
    # Places the rectangle in same position as the button
    img_rect.topleft = (curr[1], curr[2])

    if img_rect.collidepoint(event.pos) and guesses <= 5:
        # Changes the state of the button
        load.hard_mode_state = (1 - load.hard_mode_state) 
        if load.hard_mode_state == 0:
            load.instruction = "Hard mode is turned OF"
        else: 
            load.instruction = "Hard mode is turned ON"

def word_check(wordd):

    str_wordd = ''.join(wordd).upper()
    with open(".\\data\\valid_words.csv", 'r', newline='\n') as input_file:
        reader = csv.DictReader(input_file)
        for row in reader:
            for val in row.values(): 
                if val.upper() == str_wordd:
                    return True
    return False

def word_guess(word):

    global guess
    global guesses

    remaining = {}
    for ch in word:
        remaining[ch] = remaining.get(ch, 0) + 1

    for i in range(5):
        if guess[i] == word[i]:
            load.change_table_state(i, 2)
            load.change_keyboard_state(i, 2)
            remaining[guess[i]] -= 1

    # Yellows and grays (only for non-green positions)
    for i in range(5):
        if guess[i] == word[i]:
            continue  # Already handled as green
        if guess[i] in remaining and remaining[guess[i]] > 0:
            load.change_table_state(i, 4)
            # Keyboard: yellow only if not already green
            if load.keyboard_state[load.chr_int(guess[i])] != 2:
                load.change_keyboard_state(i, 4)
            remaining[guess[i]] -= 1
        else:
            load.change_table_state(i, 0)
            # Keyboard: gray only if not already green or yellow
            if load.keyboard_state[load.chr_int(guess[i])] not in (2, 4):
                load.change_keyboard_state(i, 0)

    # Counting the number of guesses
    guesses += 1
    # Converting list to string 
    str_guess = ''.join(guess)
    if str_guess != word:
        load.add_progress_bars()
    # Checking whether the word guessed is the right one
    if str_guess == word or guesses == 6:
        text = " Press ESC to quit"
        #print("RUNNING IS SET TO FALSE")
        if str_guess == word:
            load.instruction = "Congratulations, you guessed correctly " + '\n' + text
        else:
            load.instruction = f"You lost. The word was {word} " + '\n' + text
        return True
    #load.add_progress_bars()
    for i in range(len(load.frecv)):
        load.frecv[i] = 0
    guess.clear()
    return False
            
def main():
    setup()

if __name__ == "__main__":
    main()