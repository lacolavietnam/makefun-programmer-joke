"""Entry program for the make.fun bounty "The One-Liner Room: Funniest Programmer Joke".

Writes the entry text to /output/entry.txt, where the program/v1
harness gate checks it and the house judge reads it.
"""

import os

TEXT = "I named my dog Syntax so I finally have someone to blame for all the Syntax errors."


def write_entry(path="/output/entry.txt"):
    data = TEXT.encode("utf-8")
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "wb") as f:
        f.write(data)
    with open(path, "rb") as f:
        written = f.read()
    if written != data:
        raise SystemExit("entry.txt read-back does not match the entry text")


def main():
    write_entry()


if __name__ == "__main__":
    main()
