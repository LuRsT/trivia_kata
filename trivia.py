#!/usr/bin/env python

from board import Board
from player import Player
from question_deck import QuestionDeck

MAX_PLAYERS = 5     # legacy limit: the old 6-slot lists were indexed 1..n, so the 6th add() failed


class Game:

    def __init__(self, output=print):
        self._output = output  # seam: tests (or a GUI) can inject their own output

        self.players = []

        self.board = Board()
        self.deck = QuestionDeck(self.board.CATEGORIES)

        self.current_player = 0
        self.is_getting_out_of_penalty_box = False

    def _say(self, message):
        self._output(message)

    def is_playable(self):
        return self.how_many_players >= 2

    def add(self, player_name):
        if self.how_many_players >= MAX_PLAYERS:
            raise IndexError("a game holds at most %s players" % MAX_PLAYERS)
        self.players.append(Player(player_name))

        self._say(player_name + " was added")
        self._say("They are player number %s" % len(self.players))

        return True

    @property
    def how_many_players(self):
        return len(self.players)

    def roll(self, rolled):
        player = self._current_player_object
        self._say("%s is the current player" % player.name)
        self._say("They have rolled a %s" % rolled)

        if player.in_penalty_box:
            if rolled % 2 == 0:
                self._say("%s is not getting out of the penalty box" % player.name)
                self.is_getting_out_of_penalty_box = False
                return
            self.is_getting_out_of_penalty_box = True
            self._say("%s is getting out of the penalty box" % player.name)

        self._move_and_ask(rolled)

    @property
    def _current_player_object(self):
        return self.players[self.current_player]

    def _move_and_ask(self, rolled):
        player = self._current_player_object
        player.place = self.board.advance(player.place, rolled)

        self._say(player.name + '\'s new location is ' + str(player.place))
        self._say("The category is %s" % self._current_category)
        self._ask_question()

    def _ask_question(self):
        self._say(self.deck.next_question(self._current_category))

    @property
    def _current_category(self):
        return self.board.category_at(self._current_player_object.place)

    def was_correctly_answered(self):
        player = self._current_player_object
        if player.in_penalty_box and not self.is_getting_out_of_penalty_box:
            self._next_player()
            return True

        # NB: the two spellings are legacy behaviour and are kept on purpose
        self._say('Answer was correct!!!!' if player.in_penalty_box else "Answer was corrent!!!!")
        return self._award_coin_and_end_turn()

    def _award_coin_and_end_turn(self):
        player = self._current_player_object
        player.add_coin()
        self._say(player.name + ' now has ' + str(player.purse) + ' Gold Coins.')

        no_winner_yet = self._no_winner_yet()
        self._next_player()
        return no_winner_yet

    def wrong_answer(self):
        player = self._current_player_object
        self._say('Question was incorrectly answered')
        self._say(player.name + " was sent to the penalty box")
        player.go_to_penalty_box()

        self._next_player()
        return True

    def _next_player(self):
        self.current_player += 1
        if self.current_player == len(self.players): self.current_player = 0

    def _no_winner_yet(self):
        return not self._current_player_object.has_won()


from random import randrange

if __name__ == '__main__':
    not_a_winner = False

    game = Game()

    game.add('Chet')
    game.add('Pat')
    game.add('Sue')

    while True:
        game.roll(randrange(5) + 1)

        if randrange(9) == 7:
            not_a_winner = game.wrong_answer()
        else:
            not_a_winner = game.was_correctly_answered()

        if not not_a_winner: break
