"""Chain: one step after another, with a check between them.

Use it when the steps are always the same.
"""
from model import choose


def write_post(ask, topic):
    points = [line.strip("-* ") for line in ask(f"List 3 facts about {topic}. One per line, nothing else.").splitlines() if line.strip()]
    # The check is ordinary code. A bad first step should not reach the second.
    if len(points) != 3:
        raise ValueError(f"Expected 3 facts and got {len(points)}")
    return ask("Write one friendly sentence using only these facts:\n" + "\n".join(points))


def practice(prompt):
    if prompt.startswith("List"):
        return "- Bees visit flowers\n- They carry pollen\n- Many crops need them"
    return "Bees visit flowers and carry pollen, and many crops need them."


if __name__ == "__main__":
    print(write_post(choose(practice), "bees"))
