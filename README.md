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
git clone https://github.com/Saksham-2323/AscentLabs_Python_Task1.git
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
Style (name or number, Enter for classic): 2
Style set to Funny.

Your question: whats your name?
Magic 8-Ball says: Absolutely! (Terms and conditions may apply)

Your question: really
Magic 8-Ball says: My crystal ball is buffering... try again

Your question: style

Pick a response style:
  1. Classic
  2. Funny
  3. Serious
  4. Motivational
Style (name or number, Enter for classic): 4
Style set to Motivational.

Your question: how to study?
Magic 8-Ball says: Keep going, progress beats perfection

Your question: whats the mantra to win in life
Magic 8-Ball says: Yes, and you're ready for it

Your question: where to start
Magic 8-Ball says: Take the first step and the path will appear

Your question: style

Pick a response style:
  1. Classic
  2. Funny
  3. Serious
  4. Motivational
Style (name or number, Enter for classic): 3
Style set to Serious.

Your question: how to study
Magic 8-Ball says: More information is needed before deciding

Your question: like what
Magic 8-Ball says: The evidence strongly supports it

Your question: 9
Magic 8-Ball says: The evidence strongly supports it

Your question: quit
Goodbye! May your answers be ever in your favour.
```

## Screenshot
<img width="1185" height="702" alt="Screenshot 2026-12-16 005925" src="https://github.com/user-attachments/assets/689c1454-15cd-4319-aace-8a3c414ea4c1" />

<img width="1185" height="667" alt="image" src="https://github.com/user-attachments/assets/23a1939e-dae0-4dd8-99e4-c1e70801a60a" />


## Project structure

```
AscentLabs_Python_Task1/
├── magic_8_ball.py
└── README.md
```
