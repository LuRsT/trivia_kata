"""Golden master: complete random games must print exactly what the legacy code printed."""
import pathlib

import pytest

from support import PLAYER_COUNTS, SEEDS, golden_name, play

GOLDEN = pathlib.Path(__file__).parent / "golden"


@pytest.mark.parametrize("player_count", PLAYER_COUNTS)
@pytest.mark.parametrize("seed", SEEDS)
def test_game_output_matches_golden_master(seed, player_count):
    expected = (GOLDEN / golden_name(seed, player_count)).read_text()
    assert play(seed, player_count) == expected


def test_original_single_seed_golden_file_still_matches(capsys):
    import produce_golden

    produce_golden.main()
    root = pathlib.Path(__file__).parent.parent
    assert capsys.readouterr().out == (root / "golden.txt").read_text()
