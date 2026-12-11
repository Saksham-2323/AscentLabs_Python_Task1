# Magic 8-Ball (Ascent Labs Python Task 1)

A command-line Magic 8-Ball written in Python. You type a question, the ball
replies with a randomly chosen answer, and it keeps going until you type `quit`.

## Features

- Random answers picked from a list (e.g. "Yes, definitely", "Ask again later", "No chance")
- Loops until you type `quit` (any capitalisation: `quit`, `QUIT`, `Quit`)
- Handles empty input politely instead of crashing
- Handles Ctrl+C / Ctrl+D with a clean goodbye
- **Level-up extra:** four response styles (Classic, Funny, Serious, Motivational), chosen at the start and switchable any time by typing `style`

## How to run

Requires Python 3.6 or newer. No extra packages needed.

```bash
git clone https://github.com/<your-username>/AscentLabs_Python_Task1.git
cd AscentLabs_Python_Task1
python magic_8_ball.py
```

(On macOS/Linux you may need `python3` instead of `python`.)

## Commands

| Input        | What it does                       |
|--------------|------------------------------------|
| any question | Gets a random answer               |
| `style`      | Switch the response style          |
| `quit`       | Exit the program (any capitalisation) |
| *(empty)*    | Asks you to type a question        |

## Sample run

```text
=== Magic 8-Ball ===
Ask a yes/no question. Type 'style' to change style or 'quit' to leave.

Pick a response style:
  1. Classic
  2. Funny
  3. Serious
  4. Motivational
Style (name or number, Enter for classic): 
Style set to Classic.

Your question: Will I pass my exam?
Magic 8-Ball says: Yes, definitely

Your question: 
The ball can't answer silence. Please type a question.

Your question: style

Pick a response style:
  1. Classic
  2. Funny
  3. Serious
  4. Motivational
Style (name or number, Enter for classic): 4
Style set to Motivational.

Your question: Should I take the job?
Magic 8-Ball says: Believe in yourself, you've got this

Your question: QUIT
Goodbye! May your answers be ever in your favour.
```

## Screenshot

*(Add your own terminal screenshot here, e.g. `![demo](screenshot.png)`)*

## Project structure

```
AscentLabs_Python_Task1/
├── magic_8_ball.py
└── README.md
```
