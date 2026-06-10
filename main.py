import random
words = ["apple", "table", "chair", "house", "robot"]
secret_word = random.choice(words)
guessed_word = ["_"] * len(secret_word)
wrong_guesses = 0
max_wrong_guesses = 6
print("=== Hangman Game ===")
print("you have 6 incorrect guesses. ")
while wrong_guesses<max_wrong_guesses and "_" in guessed_word:
    print("\nWord:","".join(guessed_word))
    print("wrong guesses left:",max_wrong_guesses-wrong_guesses)
    guess = input("enter a letter: ")
    found = False
    for i in range(len(secret_word)):
        if secret_word[i]==guess:
            guessed_word[i] = guess
            found = True
    if found== False:
        wrong_guesses+=1
        print("Wrong guess!")
    else:
        print("correct guess!")
if("_" not in guessed_word):
     print("\nCongratulations! you guessed the word:",secret_word)
else:
     print("\nGame Over! the word was:",secret_word)