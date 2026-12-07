from trivia import Game


def test_game_writes_to_the_injected_output_not_to_stdout(capsys):
    messages = []
    game = Game(output=messages.append)
    game.add("Chet")
    game.add("Pat")
    game.roll(2)

    assert messages == [
        "Chet was added",
        "They are player number 1",
        "Pat was added",
        "They are player number 2",
        "Chet is the current player",
        "They have rolled a 2",
        "Chet's new location is 2",
        "The category is Sports",
        "Sports Question 0",
    ]
    assert capsys.readouterr().out == ""


def test_default_output_is_print(capsys):
    Game().add("Chet")
    assert capsys.readouterr().out == "Chet was added\nThey are player number 1\n"
