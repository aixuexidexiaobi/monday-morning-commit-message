#!/usr/bin/env python3
"""Entry for make.fun's "The Monday Morning Commit Message" bounty.

Prints a single git-commit-style line explaining why production broke
on Monday morning.
"""

MESSAGE = (
    "fix(prod): Friday-me shipped 'one tiny change' at 5:59 PM; "
    "Monday-me, a legally distinct person, is merely the first responder"
)


def main() -> None:
    print(MESSAGE)


if __name__ == "__main__":
    main()
