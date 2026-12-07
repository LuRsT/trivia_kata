"""Characterization tests: they pin down what the legacy Game does *today*.

They only use the public API (add, roll, was_correctly_answered, wrong_answer,
is_playable, how_many_players) and the printed output, so they stay valid while
the internals are refactored.
"""
import pytest

from trivia import Game


def lines(capsys):
    return capsys.readouterr().out.splitlines()


def game_with(*names):
    game = Game()
    for name in names:
        game.add(name)
    return game


def test_add_announces_player_and_returns_true(capsys):
    game = Game()
    assert game.add("Chet") is True
    assert lines(capsys) == ["Chet was added", "They are player number 1"]


def test_player_numbers_increase(capsys):
    game = game_with("Chet", "Pat")
    assert lines(capsys)[-2:] == ["Pat was added", "They are player number 2"]
    assert game.how_many_players == 2


def test_game_is_playable_from_two_players():
    game = Game()
    assert not game.is_playable()
    game.add("Chet")
    assert not game.is_playable()
    game.add("Pat")
    assert game.is_playable()


def test_sixth_player_is_rejected():
    # legacy quirk: the bookkeeping lists have 6 slots but are indexed 1..n,
    # so only 5 players fit and the 6th add() crashes with IndexError
    game = game_with(*"abcde")
    with pytest.raises(IndexError):
        game.add("f")


def test_roll_reports_player_move_category_and_question(capsys):
    game = game_with("Chet")
    capsys.readouterr()
    game.roll(2)
    assert lines(capsys) == [
        "Chet is the current player",
        "They have rolled a 2",
        "Chet's new location is 2",
        "The category is Sports",
        "Sports Question 0",
    ]


@pytest.mark.parametrize("location, category", [
    (0, "Pop"), (1, "Science"), (2, "Sports"), (3, "Rock"),
    (4, "Pop"), (5, "Science"), (6, "Sports"), (7, "Rock"),
    (8, "Pop"), (9, "Science"), (10, "Sports"), (11, "Rock"),
])
def test_category_of_every_square(capsys, location, category):
    game = game_with("Chet")
    # walk to the square with two rolls (both <= 6 like a real die)
    first, second = min(location, 6), location - min(location, 6)
    game.roll(first)
    if second:
        game.was_correctly_answered()
        game.roll(second)
    assert f"The category is {category}" in lines(capsys)


def test_board_wraps_around_after_square_eleven(capsys):
    game = game_with("Chet")
    game.roll(6)
    game.was_correctly_answered()
    capsys.readouterr()
    game.roll(6)  # 6 + 6 = 12 -> square 0
    assert "Chet's new location is 0" in lines(capsys)
    game.was_correctly_answered()
    game.roll(5)
    game.was_correctly_answered()
    capsys.readouterr()
    game.roll(6)  # 5 + 6 = 11, no wrap
    assert "Chet's new location is 11" in lines(capsys)


def test_questions_of_a_category_are_asked_in_order(capsys):
    game = game_with("Chet")
    game.roll(4)                 # Pop
    game.was_correctly_answered()
    game.roll(4)                 # square 8, Pop again
    out = lines(capsys)
    assert out.index("Pop Question 0") < out.index("Pop Question 1")


def test_each_category_has_its_own_question_deck(capsys):
    game = game_with("Chet")
    game.roll(1)                 # Science
    game.was_correctly_answered()
    game.roll(1)                 # square 2, Sports
    game.was_correctly_answered()
    game.roll(1)                 # square 3, Rock
    out = lines(capsys)
    assert "Science Question 0" in out
    assert "Sports Question 0" in out
    assert "Rock Question 0" in out


def test_correct_answer_gives_a_coin_and_passes_the_turn(capsys):
    game = game_with("Chet", "Pat")
    game.roll(1)
    capsys.readouterr()
    assert game.was_correctly_answered() is True
    # the legacy spelling "corrent" is part of the observable behaviour
    assert lines(capsys) == ["Answer was corrent!!!!", "Chet now has 1 Gold Coins."]
    capsys.readouterr()
    game.roll(1)
    assert lines(capsys)[0] == "Pat is the current player"


def test_turn_wraps_back_to_the_first_player(capsys):
    game = game_with("Chet", "Pat")
    game.roll(1); game.was_correctly_answered()
    game.roll(1); game.was_correctly_answered()
    capsys.readouterr()
    game.roll(1)
    assert lines(capsys)[0] == "Chet is the current player"


def test_wrong_answer_sends_player_to_penalty_box(capsys):
    game = game_with("Chet", "Pat")
    game.roll(1)
    capsys.readouterr()
    assert game.wrong_answer() is True
    assert lines(capsys) == [
        "Question was incorrectly answered",
        "Chet was sent to the penalty box",
    ]
    capsys.readouterr()
    game.roll(1)
    assert lines(capsys)[0] == "Pat is the current player"


def put_chet_in_penalty_box(capsys):
    game = game_with("Chet", "Pat")
    game.roll(1); game.wrong_answer()      # Chet: penalty box
    game.roll(1); game.was_correctly_answered()   # Pat plays, turn back to Chet
    capsys.readouterr()
    return game


def test_even_roll_keeps_player_in_penalty_box(capsys):
    game = put_chet_in_penalty_box(capsys)
    game.roll(2)
    assert lines(capsys) == [
        "Chet is the current player",
        "They have rolled a 2",
        "Chet is not getting out of the penalty box",
    ]


def test_correct_answer_while_staying_in_box_gives_no_coin(capsys):
    game = put_chet_in_penalty_box(capsys)
    game.roll(2)
    capsys.readouterr()
    assert game.was_correctly_answered() is True
    assert lines(capsys) == []          # silent: no coin, turn just passes
    game.roll(1)
    assert lines(capsys)[0] == "Pat is the current player"


def test_odd_roll_gets_player_out_of_penalty_box(capsys):
    game = put_chet_in_penalty_box(capsys)
    game.roll(3)
    assert lines(capsys) == [
        "Chet is the current player",
        "They have rolled a 3",
        "Chet is getting out of the penalty box",
        "Chet's new location is 4",
        "The category is Pop",
        "Pop Question 0",
    ]


def test_correct_answer_after_leaving_box_gives_a_coin(capsys):
    game = put_chet_in_penalty_box(capsys)
    game.roll(3)
    capsys.readouterr()
    assert game.was_correctly_answered() is True
    # note: inside the penalty-box branch the spelling is the correct one
    assert lines(capsys) == ["Answer was correct!!!!", "Chet now has 1 Gold Coins."]


def test_player_with_six_coins_wins(capsys):
    game = game_with("Chet")
    results = []
    for _ in range(6):
        game.roll(1)
        results.append(game.was_correctly_answered())
    assert results == [True] * 5 + [False]
    assert "Chet now has 6 Gold Coins." in lines(capsys)
