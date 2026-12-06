import pytest

from question_deck import QuestionDeck

CATEGORIES = ("Pop", "Science", "Sports", "Rock")


def test_questions_are_numbered_per_category():
    deck = QuestionDeck(CATEGORIES)
    assert deck.next_question("Pop") == "Pop Question 0"
    assert deck.next_question("Pop") == "Pop Question 1"
    assert deck.next_question("Rock") == "Rock Question 0"


def test_categories_do_not_share_questions():
    deck = QuestionDeck(CATEGORIES)
    deck.next_question("Science")
    assert deck.next_question("Sports") == "Sports Question 0"


def test_each_category_holds_fifty_questions():
    deck = QuestionDeck(CATEGORIES)
    for i in range(50):
        assert deck.next_question("Pop") == "Pop Question %s" % i
    with pytest.raises(IndexError):
        deck.next_question("Pop")
