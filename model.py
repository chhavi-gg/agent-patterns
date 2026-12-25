"""One function, ask(prompt), used by every example."""
import json
import os
import sys
import urllib.request

URL = "https://generativelanguage.googleapis.com/v1beta/interactions"

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")  # So emoji also work when you save the output to a file on Windows.


def ask_gemini(prompt):
    body = {"model": os.environ.get("GEMINI_MODEL", "gemini-helium"), "store": False, "input": prompt}
    request = urllib.request.Request(URL, json.dumps(body).encode(), {
        "Content-Type": "application/json",
        "x-goog-api-key": os.environ["GEMINI_API_KEY"],
        "Api-Revision": "2026-05-20",
    })
    with urllib.request.urlopen(request, timeout=90) as response:
        steps = json.load(response)["steps"]
    return "".join(part["text"] for step in steps if step["type"] == "model_output"
                   for part in step["content"] if part["type"] == "text").strip()


def choose(practice):
    """Gemini when a key is set. Otherwise the example's own prepared replies."""
    if os.environ.get("GEMINI_API_KEY"):
        return ask_gemini
    print("No GEMINI_API_KEY found, so these are prepared practice replies.\n")
    return practice
