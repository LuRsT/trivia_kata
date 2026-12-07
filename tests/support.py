"""Helpers shared by the golden-master test and its generator."""
import contextlib
import io
import random

NAMES = ["Chet", "Pat", "Sue", "Ann", "Bob"]
SEEDS = range(10)
PLAYER_COUNTS = (2, 3, 5)


def play(seed, player_count):
    """Play one complete random game and return everything it printed."""
    from trivia import Game

    random.seed(seed)
    buffer = io.StringIO()
    with contextlib.redirect_stdout(buffer):
        game = Game()
        for name in NAMES[:player_count]:
            game.add(name)
        while True:
            game.roll(random.randrange(5) + 1)
            if random.randrange(9) == 7:
                not_a_winner = game.wrong_answer()
            else:
                not_a_winner = game.was_correctly_answered()
            if not not_a_winner:
                break
    return buffer.getvalue()


def golden_name(seed, player_count):
    return f"seed{seed}_players{player_count}.txt"
