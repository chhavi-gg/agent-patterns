"""Router: decide what kind of request it is, then send it to the right helper.

Use it when different requests need different instructions.
"""
from model import choose

HELPERS = {
    "refund": "You handle refunds. Ask for the order number. Never promise money back.",
    "technical": "You fix app problems. Give one step at a time.",
    "other": "You answer general questions in one short sentence.",
}


def route(ask, message):
    label = ask(f"Reply with one word, {', '.join(HELPERS)}. What is this message about?\n\n{message}")
    label = label.strip().lower().strip(".")
    return label if label in HELPERS else "other"  # Models sometimes invent a label.


def reply(ask, message):
    label = route(ask, message)
    return label, ask(f"{HELPERS[label]}\n\nMessage: {message}")


def practice(prompt):
    if prompt.startswith("Reply with one word"):
        text = prompt.split("\n\n", 1)[1].lower()
        return "refund" if "money" in text else "Technical." if "crash" in text else "opening hours"
    return {"You h": "Sorry about that. What is your order number?", "You f": "Please close the app and open it again. Does it still crash?",
            "You a": "We are open every day from 9 to 5."}[prompt[:5]]


if __name__ == "__main__":
    ask = choose(practice)
    for message in ["I want my money back", "The app crashes when I log in", "When do you open?"]:
        label, answer = reply(ask, message)
        print(f"{message}\n  {label}: {answer}")
