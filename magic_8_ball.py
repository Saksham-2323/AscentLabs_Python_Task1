"""Magic 8-Ball: ask a question, get a random answer, repeat until you quit."""

import random

QUIT_COMMAND = "quit"
STYLE_COMMAND = "style"
DEFAULT_STYLE = "classic"

RESPONSES = {
    "classic": [
        "Yes, definitely",
        "Ask again later",
        "No chance",
        "It is certain",
        "Cannot predict now",
        "Don't count on it",
        "Signs point to yes",
        "My sources say no",
    ],
    "funny": [
        "Yes, but only if you do a little victory dance first",
        "My crystal ball is buffering... try again",
        "No chance, and I say that with love",
        "Absolutely! (Terms and conditions may apply)",
        "I'd tell you, but then I'd have to charge you",
        "Ask me again after I've had coffee",
    ],
    "serious": [
        "The evidence strongly supports it",
        "The outlook is not favourable",
        "More information is needed before deciding",
        "Proceed, but plan carefully",
        "Reconsider your approach",
        "Highly likely",
    ],
    "motivational": [
        "Yes, and you're ready for it",
        "Not yet, but every expert started as a beginner",
        "The answer is in your hands: go for it",
        "Keep going, progress beats perfection",
        "Believe in yourself, you've got this",
        "Take the first step and the path will appear",
    ],
}


def choose_style():
    """Ask the user to pick a response style and return its name."""
    style_names = list(RESPONSES)
    print("\nPick a response style:")
    for number, name in enumerate(style_names, start=1):
        print(f"  {number}. {name.title()}")

    while True:
        choice = input(f"Style (name or number, Enter for {DEFAULT_STYLE}): ").strip().lower()
        if not choice:
            return DEFAULT_STYLE
        if choice in RESPONSES:
            return choice
        if choice.isdigit() and 1 <= int(choice) <= len(style_names):
            return style_names[int(choice) - 1]
        print("I don't know that style. Please try again.")


def run_magic_8_ball():
    """Main loop: read questions and print random answers until 'quit'."""
    print("=== Magic 8-Ball ===")
    print(f"Ask a yes/no question. Type '{STYLE_COMMAND}' to change style or '{QUIT_COMMAND}' to leave.")
    style = choose_style()
    print(f"Style set to {style.title()}.")

    while True:
        question = input("\nYour question: ").strip()
        command = question.lower()

        if command == QUIT_COMMAND:
            break
        if command == STYLE_COMMAND:
            style = choose_style()
            print(f"Style set to {style.title()}.")
        elif not question:
            print("The ball can't answer silence. Please type a question.")
        else:
            print(f"Magic 8-Ball says: {random.choice(RESPONSES[style])}")

    print("Goodbye! May your answers be ever in your favour.")


def main():
    try:
        run_magic_8_ball()
    except (EOFError, KeyboardInterrupt):
        print("\nGoodbye!")


if __name__ == "__main__":
    main()
