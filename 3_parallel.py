"""Parallel: ask several reviewers at once, then combine their answers in code.

Use it when the parts don't depend on each other. It is as slow as the slowest one, not all of them added up.
"""
from concurrent.futures import ThreadPoolExecutor

from model import choose

CHECKS = {
    "facts": "Does this text make a claim that needs a source?",
    "tone": "Is this text rude?",
    "privacy": "Does this text contain private details about a person?",
}


def review(ask, text):
    def check(question):
        return ask(f"{question} Reply YES or NO only.\n\n{text}").strip().upper().startswith("YES")

    with ThreadPoolExecutor() as pool:
        answers = dict(zip(CHECKS, pool.map(check, CHECKS.values())))
    return [name for name, problem in answers.items() if problem]


def practice(prompt):
    text = prompt.split("\n\n", 1)[1]
    return "YES" if ("claim" in prompt and "%" in text) or ("private" in prompt and "@" in text) else "NO"


if __name__ == "__main__":
    text = "Our app makes students 90% faster. Ask asha@example.com."
    print(text)
    print("  problems:", ", ".join(review(choose(practice), text)) or "none")
