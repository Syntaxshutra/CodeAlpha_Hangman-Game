# 🎮 Hangman Game in Python

A simple command-line Hangman game built using Python. The player must guess the hidden word one letter at a time before running out of attempts.

## 📌 Features

* Random word selection
* Letter-by-letter guessing
* Tracks guessed letters
* Limited attempts (6 chances)
* Win and lose conditions
* Beginner-friendly Python project

## 🛠️ Technologies Used

* Python 3
* Random Module

## 🚀 How to Run

1. Clone the repository:

```bash
git clone https://github.com/your-username/hangman-game.git
```

2. Navigate to the project folder:

```bash
cd hangman-game
```

3. Run the program:

```bash
python hangman.py
```

## 📂 Project Structure

```text
hangman-game/
│
├── hangman.py
└── README.md
```

## 🎯 Sample Output

```text
Welcome to Hangman Game

Word: _ _ _ _ _ _

Enter a letter: p
Correct!

Word: p _ _ _ _ _
```

## 📖 Game Rules

1. A random word is selected by the computer.
2. The player guesses one letter at a time.
3. Correct guesses reveal the letter in the word.
4. Incorrect guesses reduce the remaining attempts.
5. The game ends when:

   * The player guesses the entire word, or
   * All attempts are used.

## 🔮 Future Improvements

* Add difficulty levels
* Use a larger word database
* Display ASCII Hangman graphics
