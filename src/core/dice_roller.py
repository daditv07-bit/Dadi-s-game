import random


def roll_dice() -> int:
    """Roll a standard six-sided Ludo die (1-6)."""
    return random.randint(1, 6)
