🕹️ Hangman — A Simple Python Word Guessing Game

A fun and minimal command-line Hangman game written in Python.
Try to guess the secret word one letter at a time before you run out of chances!

🚀 Features

🎮 Randomly selects a word from a predefined list.

🧠 Tracks both correct and incorrect guesses.

🔤 Displays the word progress as you play.

❌ Ends after 6 wrong guesses.

🏆 Congratulates you when you win!

🧩 How to Play

The computer randomly chooses a word from the list.

You have to guess one letter at a time.

Each incorrect guess reduces your remaining chances.

You win if you guess all letters before your chances run out!

🖥️ Example Gameplay
🎮 Welcome to Hangman!
Guess the word, one letter at a time.

Word: _ _ _ _ _
Guessed letters:
Incorrect guesses left: 6
Enter a letter: A
✅ Correct guess!

Word: A _ _ _ _
Guessed letters: A
Incorrect guesses left: 6
Enter a letter: B
❌ Wrong guess!

Word: A _ _ _ _
Guessed letters: A, B
Incorrect guesses left: 5


✅ Win example:

🎉 Congratulations! You guessed the word: MANGO


❌ Lose example:

💀 Game Over! The word was: PEACH

📁 Project Structure
hangman/
│
├── hangman.py      # Main game file
└── README.md       # Project documentation

🧰 Requirements

🐍 Python 3.x

No external libraries required — uses only built-in modules (random).

▶️ Run the Game

Save the code in a file named:

hangman.py


Open Command Prompt (or terminal) in the same folder.

Run:

python hangman.py

💡 Future Enhancements

🧩 Add difficulty levels (Easy / Medium / Hard)

🎨 Draw a hangman figure as you lose lives

📚 Load words from a file or API

🖥️ Add a GUI using Tkinter or PyGame

