import random

# stages = ['''
#   +---+
#   |   |
#   O   |
#  /|\  |
#  / \  |
#       |
# =========
# ''', '''
#   +---+
#   |   |
#   O   |
#  /|\  |
#  /    |
#       |
# =========
# ''', '''
#   +---+
#   |   |
#   O   |
#  /|\  |
#       |
#       |
# =========
# ''', '''
#   +---+
#   |   |
#   O   |
#  /|   |
#       |
#       |
# =========''', '''
#   +---+
#   |   |
#   O   |
#   |   |
#       |
#       |
# =========
# ''', '''
#   +---+
#   |   |
#   O   |
#       |
#       |
#       |
# =========
# ''', '''
#   +---+
#   |   |
#       |
#       |
#       |
#       |
# =========
# ''']

word_list = ["aardvark", "baboon", "camel"]
lives = 6
correct_guess = []
incorrect_guess = []
chosen_word = random.choice(word_list)
print(chosen_word)
    


display = []
for letter in chosen_word:
    display.append("_")
blank_display = ''.join(display)
print(blank_display)

while "_" in display:
    guess = input("Guess a letter: ").lower()
#    if guess == correct_guess:
#        correct_guess.append(guess)
#    else:
#        lives -= 1
#        print(lives) #delete later
#        incorrect_guess.append(guess)
#        if lives == 0:
#            print("You lose")
#            break
#    print(correct_guess)
#    print(incorrect_guess)
    guess_ctr = 0
    for letter in chosen_word:
        if guess == letter:
            # correct_guess.append(guess)
            if guess in correct_guess or guess in incorrect_guess:
                duplicate = True
                print(f"You have already guessed the letter '{guess}'. Try again")
                break
            display.remove("_")
            display.insert(chosen_word.index(letter), letter)
            guess_ctr += 1
        else:
            display.insert(chosen_word.index(letter), "_")
    if guess_ctr > 0:
        correct_guess.append(guess)
    else:
        if not duplicate:
            lives -= 1
            incorrect_guess.append(guess)
        # else:
            # lives -= 1
            # print(lives) #delete later
            # incorrect_guess.append(guess)
            
    if lives == 0:
        print("You lose")
        break
    word_part = ''.join(display)
    print(correct_guess)
    print(incorrect_guess)
    print(word_part)
    duplicate = False        
#     TODO-6: - Print 'display' and you should see the guessed letter in the correct
#     position and every other letter replace with "_".
#     Hint - Don't worry about getting the user to guess the next letter. We'll tackle
#     that in step 7.

#     TODO-7: - Use a while loop to let the user guess again. The loop should only stop
#     once the user has guessed all the letters in the chosen_word and 'display' has no
#     more blanks ("_"). Then you can tell the user they've won.
#     TODO-8: - Create a variable called 'lives' to keep track of the number of lives left.
#     Set 'lives' to equal 6.
#     Check guessed letter
#     TODO-9: - If guess is not a letter in the chosen_word,
#     Then reduce 'lives' by 1.
#     If lives goes down to 0 then the game should stop and it should print "You lose."
#     Join all the elements in the list and turn it into a String.
#     Check if user has got all letters.