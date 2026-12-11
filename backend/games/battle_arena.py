"""Battle Arena: turn-based duel against a bot. The server resolves each turn."""
import random

MAX_HP = 100
MOVES = ("attack", "defend", "charge", "special")
SPECIAL_COST = 3
MAX_SCORE = 1000


def new_state():
    return {"player_hp": MAX_HP, "bot_hp": MAX_HP, "player_energy": 0, "bot_energy": 0}


def bot_move(state):
    if state["bot_energy"] >= SPECIAL_COST and random.random() < 0.7:
        return "special"
    weights = {"attack": 45, "defend": 25, "charge": 30, "special": 0}
    return random.choices(list(weights), weights=list(weights.values()))[0]


def _damage(move, defender_move):
    if move == "attack":
        dmg = random.randint(14, 20)
    elif move == "special":
        dmg = random.randint(32, 40)
    else:
        return 0
    return dmg // 2 if defender_move == "defend" else dmg


def resolve_turn(state, player_move, bot_choice=None):
    if player_move not in MOVES:
        raise ValueError("Unknown move")
    s = {k: int(state[k]) for k in new_state()}
    if player_move == "special" and s["player_energy"] < SPECIAL_COST:
        player_move = "charge"
    bot_choice = bot_choice or bot_move(s)
    if bot_choice == "special" and s["bot_energy"] < SPECIAL_COST:
        bot_choice = "charge"

    log = []
    for who, move, other in (("You", player_move, bot_choice), ("Bot", bot_choice, player_move)):
        key = "player" if who == "You" else "bot"
        if move == "charge":
            s[f"{key}_energy"] += 1
            log.append(f"{who} charged up.")
        elif move == "defend":
            log.append(f"{who} braced for impact.")
    for who, move, other in (("You", player_move, bot_choice), ("Bot", bot_choice, player_move)):
        key, foe = ("player", "bot") if who == "You" else ("bot", "player")
        if move in ("attack", "special"):
            if move == "special":
                s[f"{key}_energy"] -= SPECIAL_COST
            dmg = _damage(move, other)
            s[f"{foe}_hp"] = max(0, s[f"{foe}_hp"] - dmg)
            log.append(f"{who} used {move} for {dmg} damage.")

    winner = None
    if s["bot_hp"] <= 0 and s["player_hp"] <= 0:
        winner = "draw"
    elif s["bot_hp"] <= 0:
        winner = "player"
    elif s["player_hp"] <= 0:
        winner = "bot"
    score = 100 + s["player_hp"] * 5 if winner == "player" else 0
    return {"state": s, "player_move": player_move, "bot_move": bot_choice,
            "log": log, "winner": winner, "score": score}


def validate_score(score):
    return 0 <= score <= MAX_SCORE
