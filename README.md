# Hangman-Game
Marvel Hangman is a terminal-based Python word-guessing game where players try to uncover a randomly selected Marvel character name before running out of lives. Each wrong guess progresses an ASCII-art hangman drawing, while spaces and punctuation are automatically revealed.
# Marvel Hangman

A terminal-based Python word-guessing game where you uncover a randomly selected Marvel character name before running out of lives.

## Features
- **Random Character Selection:** Picks from a built-in list of Marvel characters each round.
- **ASCII Art Stages:** 7 visual stages (6 wrong guesses allowed).
- **Case-Insensitive Matching:** Reveals every matching letter position regardless of uppercase/lowercase guesses.
- **Input Validation:** Rejects empty, non-letter, or multi-character inputs and ignores duplicate guesses without deducting a life.
- **Replay Loop:** Play consecutive rounds from the terminal.

## Requirements
- Python 3.10+ (uses standard library only; no external packages required)

## How to Run
```bash
python hangman.py
```

## Project Structure
```text
.
├── .gitignore
├── hangman.py
└── README.md
```
