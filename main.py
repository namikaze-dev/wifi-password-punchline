"""One line of comedy about Wi-Fi passwords, built on a single trick.

Every house has the same ritual: a guest asks for the password, someone
recites a string of random characters, and the guest types it wrong twice
before giving up. This entry makes the password itself the joke — it is
the word "incorrect" — so the router's own error message becomes the
punchline, and the sting lands twice: once when the guest mistypes, and
again when the network helpfully agrees with them. The whole joke is a
single line in the guest's voice, written out to the entry file when
this script runs.
"""
import os

TEXT = "Our Wi-Fi password is 'incorrect' — when guests mistype it, the router confirms: 'Your password is incorrect.'"


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)
    print(f"Wrote {len(TEXT)} characters to /output/entry.txt")


if __name__ == "__main__":
    main()
