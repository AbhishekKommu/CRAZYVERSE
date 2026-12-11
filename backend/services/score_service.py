from backend.games import battle_arena, crazy_challenges, crazy_race, dance_madness
from backend.models.achievement import Achievement
from backend.models.game import Game
from backend.models.score import Score
from backend.models.user import User


VALIDATORS = {
    "crazy-race": crazy_race.validate_score,
    "dance-madness": dance_madness.validate_score,
    "crazy-challenges": crazy_challenges.validate_score,
    "battle-arena": battle_arena.validate_score,
}


def validate_score(game, score):
    try:
        score = int(score)
    except (TypeError, ValueError):
        return False, 0
    check = VALIDATORS.get(game)
    return bool(check and check(score)), score


def submit_score(user, game, score):
    """Validate and store a score, award XP and achievements."""
    if Game.get(game) is None:
        return None, "Unknown game."
    ok, score = validate_score(game, score)
    if not ok:
        return None, "That score does not look right."

    previous_best = Score.best(user["id"], game)
    Score.add(user["id"], game, score)
    User.add_xp(user["id"], max(1, score // 10))

    unlocked = []
    checks = [
        ("first_game", True),
        ("score_500", score >= 500),
        ("score_2000", score >= 2000),
        ("all_games", len(Score.games_played(user["id"])) >= len(Game.slugs())),
        ("ten_games", Score.count(user["id"]) >= 10),
    ]
    for code, passed in checks:
        if passed:
            ach = Achievement.unlock(user["id"], code)
            if ach:
                unlocked.append(ach)

    fresh = User.public(User.by_id(user["id"]))
    return {
        "score": score,
        "best": max(previous_best, score),
        "new_best": score > previous_best,
        "xp": fresh["xp"],
        "level": fresh["level"],
        "achievements": unlocked,
    }, None
