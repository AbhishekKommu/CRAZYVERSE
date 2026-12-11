"""Dance Madness: repeat the arrow sequence."""
import random

MOVES = ["left", "up", "down", "right"]
MAX_SCORE = 20000


def sequence(level=1):
    level = max(1, min(int(level), 30))
    length = min(3 + level, 20)
    return [random.choice(MOVES) for _ in range(length)]


def validate_score(score):
    return 0 <= score <= MAX_SCORE
