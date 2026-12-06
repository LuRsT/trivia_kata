import pytest

from board import Board

EXPECTED = ["Pop", "Science", "Sports", "Rock"] * 3


@pytest.mark.parametrize("place", range(12))
def test_category_of_every_square(place):
    assert Board().category_at(place) == EXPECTED[place]


def test_advance_moves_forward():
    assert Board().advance(3, 2) == 5


def test_advance_reaching_last_square_does_not_wrap():
    assert Board().advance(5, 6) == 11


def test_advance_wraps_after_last_square():
    assert Board().advance(11, 1) == 0
    assert Board().advance(10, 6) == 4
