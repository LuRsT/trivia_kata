from player import Player


def test_new_player_starts_on_square_zero_with_empty_purse():
    player = Player("Chet")
    assert (player.name, player.place, player.purse) == ("Chet", 0, 0)
    assert player.in_penalty_box is False


def test_add_coin_increases_purse():
    player = Player("Chet")
    player.add_coin()
    player.add_coin()
    assert player.purse == 2


def test_player_wins_with_exactly_six_coins():
    player = Player("Chet")
    for _ in range(5):
        player.add_coin()
    assert not player.has_won()
    player.add_coin()
    assert player.has_won()


def test_go_to_penalty_box():
    player = Player("Chet")
    player.go_to_penalty_box()
    assert player.in_penalty_box is True
