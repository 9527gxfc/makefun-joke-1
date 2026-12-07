#!/usr/bin/env python3
"""make.fun entry: Viral AI One-Line Jokes.
Writes the contest entry to /output/entry.txt (UTF-8, 1-180 chars)."""
import os

ENTRY = "I asked an AI to tell me a joke. It said: 'I'm still loading the punchline. Please hold.'"

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print("Wrote /output/entry.txt")

if __name__ == "__main__":
    main()
