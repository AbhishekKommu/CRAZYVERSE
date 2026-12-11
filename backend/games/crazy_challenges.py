"""Crazy Challenges: quick-fire puzzles with signed answers (no cheating via devtools)."""
import random

from flask import current_app
from itsdangerous import BadSignature, URLSafeTimedSerializer

MAX_SCORE = 5000
COLORS = ["red", "blue", "green", "yellow", "purple", "orange"]
WORDS = ["crazy", "arena", "dance", "turbo", "coins", "verse", "robot", "jungle",
         "rocket", "planet", "castle", "dragon", "pirate", "magic"]
GROUPS = {
    "fruit": ["apple", "banana", "grape", "mango", "peach", "cherry"],
    "animal": ["tiger", "panda", "eagle", "shark", "horse", "rabbit"],
    "vehicle": ["car", "train", "plane", "bike", "boat", "truck"],
    "colour": ["red", "blue", "green", "pink", "black", "white"],
    "planet": ["mars", "venus", "earth", "saturn", "jupiter", "mercury"],
}
DAYS = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]
ROMAN = {1: "I", 2: "II", 3: "III", 4: "IV", 5: "V", 6: "VI", 7: "VII", 8: "VIII",
         9: "IX", 10: "X", 11: "XI", 12: "XII", 13: "XIII", 14: "XIV", 15: "XV",
         16: "XVI", 17: "XVII", 18: "XVIII", 19: "XIX", 20: "XX"}
EMOJIS = ["🍎", "⭐", "🚀", "🐸", "🎈", "🍕"]


def _serializer():
    return URLSafeTimedSerializer(current_app.config["SECRET_KEY"], salt="challenge")


def _options(correct, pool, size=4):
    """Return `size` distinct shuffled options that always include `correct`."""
    opts = [str(correct)]
    for item in pool:
        if len(opts) >= size:
            break
        if str(item) not in opts:
            opts.append(str(item))
    random.shuffle(opts)
    return opts


def _near(answer, spread=(-3, -2, -1, 1, 2, 3, 10)):
    """Wrong numeric answers close to the right one."""
    pool = [answer + d for d in spread]
    random.shuffle(pool)
    return pool


# ---------------- number challenges ----------------
def _math():
    a, b = random.randint(2, 12), random.randint(2, 12)
    op = random.choice(["+", "-", "x"])
    answer = a + b if op == "+" else a - b if op == "-" else a * b
    return f"{a} {op} {b} = ?", _options(answer, _near(answer)), answer


def _next_number():
    start, step = random.randint(1, 9), random.randint(2, 6)
    seq = [start + step * i for i in range(4)]
    answer = start + step * 4
    return f"What comes next? {', '.join(map(str, seq))}, ?", _options(answer, _near(answer)), answer


def _double_pattern():
    start = random.randint(1, 5)
    seq = [start * 2 ** i for i in range(4)]
    answer = start * 2 ** 4
    return f"What comes next? {', '.join(map(str, seq))}, ?", _options(answer, _near(answer, (-4, -2, 2, 4, 8))), answer


def _square():
    n = random.randint(2, 12)
    answer = n * n
    return f"What is {n} x {n}?", _options(answer, _near(answer, (-2, -1, 1, 2, n, -n))), answer


def _bigger():
    a, b = random.sample(range(10, 100), 2)
    answer = max(a, b)
    return "Which number is bigger?", _options(answer, [min(a, b)], size=2), answer


def _even_count():
    nums = [random.randint(1, 50) for _ in range(6)]
    answer = sum(1 for n in nums if n % 2 == 0)
    return f"How many even numbers? {', '.join(map(str, nums))}", _options(answer, [0, 1, 2, 3, 4, 5, 6]), answer


def _percent():
    base = random.choice([20, 40, 60, 80, 100, 120, 200])
    pct = random.choice([10, 25, 50])
    answer = base * pct // 100
    return f"What is {pct}% of {base}?", _options(answer, _near(answer, (-5, -2, 2, 5, 10))), answer


def _binary():
    n = random.randint(1, 15)
    return f"What is binary {n:b} in decimal?", _options(n, _near(n, (-2, -1, 1, 2, 3))), n


def _true_false():
    a, b = random.randint(2, 20), random.randint(2, 20)
    real = a + b
    truthful = random.random() < 0.5
    shown = real if truthful else real + random.choice([-2, -1, 1, 2, 10])
    answer = "True" if truthful else "False"
    return f"True or false: {a} + {b} = {shown}", ["True", "False"], answer


def _roman():
    n = random.randint(1, 20)
    answer = ROMAN[n]
    pool = [ROMAN[m] for m in random.sample(sorted(ROMAN), 8) if m != n]
    return f"What is {n} in Roman numerals?", _options(answer, pool), answer


# ---------------- word challenges ----------------
def _reverse():
    word = random.choice(WORDS)
    answer = word[::-1]
    pool = [word, word[1:] + word[0], word[-1] + word[:-1], "".join(sorted(word))]
    return f"Reverse the word '{word}'", _options(answer, pool), answer


def _unscramble():
    word = random.choice(WORDS)
    letters = list(word)
    for _ in range(10):
        random.shuffle(letters)
        if "".join(letters) != word:
            break
    others = [w for w in WORDS if w != word]
    random.shuffle(others)
    return f"Unscramble: {''.join(letters).upper()}", _options(word, others), word


def _missing_letter():
    word = random.choice(WORDS)
    i = random.randrange(len(word))
    shown = word[:i] + "_" + word[i + 1:]
    wrong = [c for c in "abcdefghijklmnopqrstuvwxyz" if c != word[i]]
    random.shuffle(wrong)
    return f"Which letter is missing? {shown}", _options(word[i], wrong), word[i]


def _count_letter():
    word = random.choice(["banana", "balloon", "strawberry", "mississippi", "coconut", "pineapple"])
    letter = random.choice(sorted(set(word)))
    answer = word.count(letter)
    return f"How many times does '{letter}' appear in '{word}'?", _options(answer, [1, 2, 3, 4, 5]), answer


def _alphabetical():
    words = random.sample(WORDS, 4)
    answer = min(words)
    return "Which word comes first in the alphabet?", _options(answer, words), answer


def _letter_pattern():
    alphabet = "abcdefghijklmnopqrstuvwxyz"
    step = random.randint(1, 3)
    start = random.randint(0, 26 - step * 5 - 1)
    seq = [alphabet[start + step * i] for i in range(4)]
    answer = alphabet[start + step * 4]
    wrong = [c for c in alphabet if c != answer]
    random.shuffle(wrong)
    return f"What letter comes next? {', '.join(seq)}, ?", _options(answer, wrong), answer


# ---------------- logic and observation ----------------
def _color():
    word, ink = random.sample(COLORS, 2)
    others = [c for c in COLORS if c != ink]
    random.shuffle(others)
    return f"The word is '{word}' written in {ink} ink. What colour is the ink?", _options(ink, others), ink


def _odd_one_out():
    main, odd = random.sample(list(GROUPS), 2)
    three = random.sample(GROUPS[main], 3)
    intruder = random.choice(GROUPS[odd])
    return "Which one does not belong?", _options(intruder, three), intruder


def _day_math():
    start = random.randrange(7)
    n = random.randint(2, 20)
    answer = DAYS[(start + n) % 7]
    wrong = [d for d in DAYS if d != answer]
    random.shuffle(wrong)
    return f"If today is {DAYS[start]}, what day is it in {n} days?", _options(answer, wrong), answer


def _emoji_count():
    target = random.choice(EMOJIS)
    count = random.randint(2, 8)
    others = [e for e in EMOJIS if e != target]
    items = [target] * count + [random.choice(others) for _ in range(random.randint(3, 8))]
    random.shuffle(items)
    return f"How many {target} are there? {' '.join(items)}", _options(count, _near(count, (-2, -1, 1, 2, 3))), count


CHALLENGES = {
    "math": _math, "next_number": _next_number, "double_pattern": _double_pattern,
    "square": _square, "bigger": _bigger, "even_count": _even_count,
    "percent": _percent, "binary": _binary, "true_false": _true_false, "roman": _roman,
    "reverse": _reverse, "unscramble": _unscramble, "missing_letter": _missing_letter,
    "count_letter": _count_letter, "alphabetical": _alphabetical, "letter_pattern": _letter_pattern,
    "color": _color, "odd_one_out": _odd_one_out, "day_math": _day_math, "emoji_count": _emoji_count,
}


def make_challenge(kind=None):
    """Build a random challenge, or a specific one when `kind` is a key of CHALLENGES."""
    builder = CHALLENGES.get(kind) or random.choice(list(CHALLENGES.values()))
    prompt, options, answer = builder()
    token = _serializer().dumps(str(answer))
    return {"prompt": prompt, "options": options, "token": token}


def check_answer(token, answer, max_age=30):
    try:
        expected = _serializer().loads(token, max_age=max_age)
    except BadSignature:
        return False
    return str(answer) == expected


def validate_score(score):
    return 0 <= score <= MAX_SCORE