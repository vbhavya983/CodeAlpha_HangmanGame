import random
print("Let's start the Game \nHint:-Fruit")

word_list = ["mango", "banana", "orange", "apple","grapes","berry"] #list of fruits for guessing
lives = 8               #player will have 8 chances

chosen_word = random.choice(word_list)
# print(chosen_word)  # Uncomment only for testing

display = []
for _ in range(len(chosen_word)):           
    display.append('_')

print(display)
#print "_" in place of letters and if player guess the correct letter blank is replaced by the correct letter
game_over = False

while not game_over:
    guessed_letter = input("Guess a letter: ").lower()

    if guessed_letter in display:
        print("You already guessed this letter.")

    for position in range(len(chosen_word)):
        letter = chosen_word[position]
        if letter == guessed_letter:
            display[position] = guessed_letter

    print(display)

    if guessed_letter not in chosen_word:
        lives -= 1
        print(f"Wrong guess. Lives left: {lives}")
        if lives == 0:
            game_over = True
            print("You lose:(")

    if '_' not in display:
        game_over = True
        print("You win :)")
print("Thank you!")