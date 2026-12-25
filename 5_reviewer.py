"""Writer and reviewer: write, check, fix, and repeat until it passes.

Use it when you can say clearly what "good" means.
"""
from model import choose


def problems(text, limit=12):
    """Check with code whatever code can check. It is free and never changes its mind."""
    found = []
    if len(text.split()) > limit:
        found.append(f"It has {len(text.split())} words. The limit is {limit}.")
    if "!" in text:
        found.append("Remove the exclamation marks.")
    return found


def write(ask, task, most_tries=3):
    text = ask(task)
    for _ in range(most_tries):
        found = problems(text)
        if not found:
            return text
        print(f"  draft: {text}\n  fix:   {' '.join(found)}")
        text = ask(f"{task}\n\nYour draft:\n{text}\n\nFix these problems:\n" + "\n".join(found))
    if problems(text):
        raise RuntimeError("Still not good enough. A person should look at it.")
    return text


def practice(prompt):
    if "Your draft" not in prompt:
        return "Come and join our truly amazing coding club where you will learn so many new things!"
    return "Join our coding club and build your first app!" if "It has" in prompt else "Join our coding club and build your first app."


if __name__ == "__main__":
    print("Final:", write(choose(practice), "Write one line inviting students to a coding club. 12 words at most."))
