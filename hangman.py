import random

# Small list of 5 predefined words
words = ["apple", "banana", "grape", "mango", "peach"]

# Choose a random word
word_to_guess = random.choice(words).upper()
word_display = ["_"] * len(word_to_guess)
guessed_letters = set()
incorrect_guesses = 0
max_incorrect = 6

print("🎮 Welcome to Hangman!")
print("Guess the word, one letter at a time.\n")

# Game loop
while incorrect_guesses < max_incorrect and "_" in word_display:
    print("Word:", " ".join(word_display))
    print(f"Guessed letters: {', '.join(sorted(guessed_letters))}")
    print(f"Incorrect guesses left: {max_incorrect - incorrect_guesses}")
    
    guess = input("Enter a letter: ").upper()

    if len(guess) != 1 or not guess.isalpha():
        print("⚠️ Please enter a single letter.\n")
        continue

    if guess in guessed_letters:
        print("⚠️ You already guessed that letter.\n")
        continue

    guessed_letters.add(guess)

    if guess in word_to_guess:
        print("✅ Correct guess!\n")
        # Reveal all positions of the guessed letter
        for i, letter in enumerate(word_to_guess):
            if letter == guess:
                word_display[i] = guess
    else:
        print("❌ Wrong guess!\n")
        incorrect_guesses += 1

# End of game
if "_" not in word_display:
    print(f"🎉 Congratulations! You guessed the word: {word_to_guess}")
else:
    print(f"💀 Game Over! The word was: {word_to_guess}")
