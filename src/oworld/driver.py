import sys

from oworld.engine import Engine


def passes_requirements():
    try:
        import pygame  # noqa: F401
    except ImportError:
        return False
    return True


def print_requirements():
    sys.__stderr__.write(
        """
Overworld Requirements:

    pygame-ce (https://github.com/pygame-community/pygame-ce)
"""
    )


def main():
    if passes_requirements():
        Engine().run()
    else:
        print_requirements()


if __name__ == "__main__":
    main()
