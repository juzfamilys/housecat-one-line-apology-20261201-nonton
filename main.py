#!/usr/bin/env python3
"""Sincerely Not Sorry: A Housecat's One-Line Apology.

One single sentence: the apology a housecat gives after knocking a full
cup of coffee onto a keyboard, with no genuine regret anywhere in it.
"""

LINE = (
    "I'm sorry your keyboard is swimming in coffee \u2014 but it parked "
    "itself in my sunbeam for three hours, and even you have to admit "
    "it was asking for it."
)


def apology():
    """Return the cat's official statement, regret-free as required."""
    return LINE


def main():
    print(apology())


if __name__ == "__main__":
    main()
