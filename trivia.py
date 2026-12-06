#!/usr/bin/env python

BOARD_SIZE = 12     # squares on the board; positions are 0 .. BOARD_SIZE - 1
COINS_TO_WIN = 6    # gold coins a player needs to win
QUESTIONS_PER_CATEGORY = 50
PLAYER_SLOTS = 6    # size of the per-player bookkeeping lists (index 0 is never used)


class Game:

    def __init__(self):

        self.players = []
        self.places = [0] * PLAYER_SLOTS
        self.purses = [0] * PLAYER_SLOTS
        self.in_penalty_box = [0] * PLAYER_SLOTS

        self.pop_questions = []
        self.science_questions = []
        self.sports_questions = []
        self.rock_questions = []

        self.current_player = 0
        self.is_getting_out_of_penalty_box = False

        for i in range(QUESTIONS_PER_CATEGORY):
            self.pop_questions.append("Pop Question %s" % i)
            self.science_questions.append("Science Question %s" % i)
            self.sports_questions.append("Sports Question %s" % i)
            self.rock_questions.append(self.create_rock_question(i))

    def create_rock_question(self, index):
        return "Rock Question %s" % index

    def is_playable(self):
        return self.how_many_players >= 2

    def add(self, player_name):
        self.players.append(player_name)
        self.places[self.how_many_players] = 0
        self.purses[self.how_many_players] = 0
        self.in_penalty_box[self.how_many_players] = False

        print(player_name + " was added")
        print("They are player number %s" % len(self.players))

        return True

    @property
    def how_many_players(self):
        return len(self.players)

    def roll(self, rolled):
        print("%s is the current player" % self.players[self.current_player])
        print("They have rolled a %s" % rolled)

        if self.in_penalty_box[self.current_player]:
            if rolled % 2 == 0:
                print("%s is not getting out of the penalty box" % self.players[self.current_player])
                self.is_getting_out_of_penalty_box = False
                return
            self.is_getting_out_of_penalty_box = True
            print("%s is getting out of the penalty box" % self.players[self.current_player])

        self._move_and_ask(rolled)

    def _move_and_ask(self, rolled):
        self.places[self.current_player] = self.places[self.current_player] + rolled
        if self.places[self.current_player] >= BOARD_SIZE:
            self.places[self.current_player] = self.places[self.current_player] - BOARD_SIZE

        print(self.players[self.current_player] +
                    '\'s new location is ' +
                    str(self.places[self.current_player]))
        print("The category is %s" % self._current_category)
        self._ask_question()

    def _ask_question(self):
        if self._current_category == 'Pop': print(self.pop_questions.pop(0))
        if self._current_category == 'Science': print(self.science_questions.pop(0))
        if self._current_category == 'Sports': print(self.sports_questions.pop(0))
        if self._current_category == 'Rock': print(self.rock_questions.pop(0))

    @property
    def _current_category(self):
        if self.places[self.current_player] == 0: return 'Pop'
        if self.places[self.current_player] == 4: return 'Pop'
        if self.places[self.current_player] == 8: return 'Pop'
        if self.places[self.current_player] == 1: return 'Science'
        if self.places[self.current_player] == 5: return 'Science'
        if self.places[self.current_player] == 9: return 'Science'
        if self.places[self.current_player] == 2: return 'Sports'
        if self.places[self.current_player] == 6: return 'Sports'
        if self.places[self.current_player] == 10: return 'Sports'
        return 'Rock'

    def was_correctly_answered(self):
        in_penalty_box = self.in_penalty_box[self.current_player]
        if in_penalty_box and not self.is_getting_out_of_penalty_box:
            self._next_player()
            return True

        # NB: the two spellings are legacy behaviour and are kept on purpose
        print('Answer was correct!!!!' if in_penalty_box else "Answer was corrent!!!!")
        return self._award_coin_and_end_turn()

    def _award_coin_and_end_turn(self):
        self.purses[self.current_player] += 1
        print(self.players[self.current_player] +
            ' now has ' +
            str(self.purses[self.current_player]) +
            ' Gold Coins.')

        winner = self._no_winner_yet()
        self._next_player()
        return winner

    def wrong_answer(self):
        print('Question was incorrectly answered')
        print(self.players[self.current_player] + " was sent to the penalty box")
        self.in_penalty_box[self.current_player] = True

        self._next_player()
        return True

    def _next_player(self):
        self.current_player += 1
        if self.current_player == len(self.players): self.current_player = 0

    def _no_winner_yet(self):
        return not (self.purses[self.current_player] == COINS_TO_WIN)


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
