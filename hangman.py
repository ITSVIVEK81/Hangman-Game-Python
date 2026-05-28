import random

print("=" * 50)
print("             HANGMAN GAME")
print("=" * 50)

words = ["python", "computer", "coding", "programming", "developer"]

secret_word = random.choice(words)

guessed_letters = []
attempts = 6

while attempts > 0:

    display_word = ""

    for letter in secret_word:
        if letter in guessed_letters:
            display_word += letter + " "
        else:
            display_word += "_ "

    print("\nWord:", display_word)

    if "_" not in display_word:
        print("\nCongratulations! You won.")
        break

    guess = input("Guess a letter: ").lower()

    if guess in guessed_letters:
        print("You already guessed that letter.")

    elif guess in secret_word:
        print("Correct Guess!")
        guessed_letters.append(guess)

    else:
        print("Wrong Guess!")
        attempts -= 1
        guessed_letters.append(guess)

    print("Remaining Attempts:", attempts)

if attempts == 0:
    print("\nGame Over!")
    print("The word was:", secret_word)
