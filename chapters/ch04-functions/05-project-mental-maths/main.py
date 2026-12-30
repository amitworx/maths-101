"""A quiz that gets harder as you get better."""

import random


def make_question(level):
    """Return a question as text, together with its answer."""
    top = level * 10
    a = random.randint(2, top)
    b = random.randint(2, top)
    kind = random.choice(["+", "-", "×"])
    if kind == "+":
        return f"{a} + {b}", a + b
    if kind == "-":
        return f"{a + b} - {b}", a
    return f"{a} × {b}", a * b


def ask(question, answer):
    """Ask one question. Return True if the reply is right."""
    reply = input(f"{question} = ")
    if reply.strip() == str(answer):
        print("Right!")
        return True
    print(f"Not quite. It's {answer}.")
    return False


def quiz(questions=5):
    """Run the quiz and return the score."""
    level = 1
    score = 0
    for _ in range(questions):
        question, answer = make_question(level)
        if ask(question, answer):
            score += 1
            level += 1
        elif level > 1:
            level -= 1
    return score


random.seed(8)  # remove this line for new questions each time
print(f"You scored {quiz()} out of 5.")
