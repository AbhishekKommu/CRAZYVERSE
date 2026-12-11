"""Crazy Race: endless lane runner. Server hands out the tuning, client plays it."""
import random

MAX_SCORE = 60000


def config():
    return {
        "seed": random.randint(1, 1_000_000),
        "lanes": 3,
        "base_speed": 280,
        "acceleration": 8,
        "max_speed": 760,
        "coin_value": 25,
    }


def validate_score(score):
    return 0 <= score <= MAX_SCORE
