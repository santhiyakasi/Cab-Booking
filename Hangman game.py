import random

words = ["python", "string", "lambda", "tuple", "error"]

# Select random word
secret_word = random.choice(words)

guessed_letters = []
attempts = 6

print("Start the Hangman Game!")

while attempts > 0:

    display_word = ""

    for letter in secret_word:
        if letter in guessed_letters:
            display_word += letter
        else:
            display_word += "_"

    print("\nWord:", display_word)
    print("Remaining attempts:", attempts)

    # Check winning condition
    if all(letter in guessed_letters for letter in secret_word):
        print("\nCongrats! You guessed the correct word!")
        break

    guess = input("\nGuess a letter: ").lower()

    # Check input
    if len(guess) != 1 or not guess.isalpha():
        print("Enter only one letter!")
        continue

    # Check repeated letter
    if guess in guessed_letters:
        print("You already guessed that letter!")
        continue

    guessed_letters.append(guess)

    # Check guess
    if guess in secret_word:
        print("Correct guess!")
    else:
        attempts -= 1
        print("Wrong guess!")

else:
    print("\nGame Over!")
    print("The correct word was:", secret_word)

print("\nThank you for playing!")