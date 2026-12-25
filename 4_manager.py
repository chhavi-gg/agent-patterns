"""Manager and workers: a manager splits the job, workers do the parts, the manager joins them.

Use it when you can't know the parts in advance.
"""
import json
from concurrent.futures import ThreadPoolExecutor

from model import choose

MOST_WORKERS = 4  # Without a limit, one odd plan can become a very large bill.


def do(ask, job):
    plan = ask(f"Split this job into 2 to {MOST_WORKERS} parts. Reply with a JSON list of strings only.\n\n{job}")
    parts = json.loads(plan[plan.index("["):plan.rindex("]") + 1])[:MOST_WORKERS]
    with ThreadPoolExecutor() as pool:
        # Each worker sees only its own part, not the other workers' words.
        results = list(pool.map(lambda part: ask(f"Do this part of a larger job in one line: {part}"), parts))
    notes = "\n".join(f"{part}: {result}" for part, result in zip(parts, results))
    return parts, ask(f"Join these into one short answer to: {job}\n\n{notes}")


def practice(prompt):
    if prompt.startswith("Split"):
        return '```json\n["Find a room", "Invite people", "Plan the talks"]\n```'
    if prompt.startswith("Do this part"):
        return {"Find a room": "Book the library for 30 people.", "Invite people": "Post in two student groups.",
                "Plan the talks": "Two talks of 20 minutes."}[prompt.split(": ", 1)[1]]
    return "Book the library, post in two student groups, and run two 20-minute talks."


if __name__ == "__main__":
    parts, answer = do(choose(practice), "Plan a small student meetup")
    print("Parts:", ", ".join(parts))
    print("Answer:", answer)
