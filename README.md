# SCD-Group-8-Refactoring

Refactoring of the **Trivia Game** legacy code (Group 8, Software Construction & Development).

* Legacy source: [LuRsT/trivia_kata](https://github.com/LuRsT/trivia_kata) (a Python 3 copy of [jbrains/trivia](https://github.com/jbrains/trivia))
* Refactoring focus: **Large Class, extract cohesive responsibilities, seams**
* Rule of the project: *external behaviour never changes*. Every refactoring is guarded by
  characterization tests and a golden-master test that must pass before and after each step.

## The game in one paragraph

2 to 5 players move around a 12-square board. Each square belongs to a category
(Pop, Science, Sports, Rock). A player rolls a die, moves, and answers a question from that
category. A correct answer earns a gold coin, a wrong answer sends the player to the penalty box
(only an odd roll gets them out again). The first player to own 6 coins wins.

## Group members

| Name | Roll No. | Responsibility |
|------|----------|----------------|
| _Member 1 name_ | _roll no._ | Repository setup, README, extract-method branch |
| _Member 2 name_ | _roll no._ | Tests, magic numbers / rename branch |
| _Member 3 name_ | _roll no._ | Question-deck / lookup branches, CI |
| _Member 4 name_ | _roll no._ | Analysis and UML, Player / Board / output-seam branches |

## Requirements

* Python 3.13 or newer (3.10+ also works)
* `pytest` (`pip install pytest`), or [`uv`](https://docs.astral.sh/uv/)

## How to run

```bash
# play one random game (prints the whole game to the console)
python3 trivia.py

# run the whole test suite (unit + characterization + golden master)
python3 -m pytest -q          # or: make        (uses uv)

# replay the original single-seed golden master
python3 produce_golden.py | diff - golden.txt && echo "golden OK"
```

## Project structure (after refactoring)

| File | Responsibility |
|------|----------------|
| `trivia.py` | `Game` - public facade; coordinates turns, penalty-box rules and scoring; also the console entry point |
| `player.py` | `Player` - name, square, gold coins, penalty-box status, win rule |
| `board.py` | `Board` - 12 squares, their categories, wrap-around movement |
| `question_deck.py` | `QuestionDeck` - 50 questions per category, asked in order |
| `tests/` | unit tests per class, characterization tests, golden-master test (`tests/golden/`) |

## Branching strategy

| Branch | Purpose |
|--------|---------|
| `main` | Protected. Only receives the final release PR from `develop`. |
| `develop` | Integration branch. Every refactoring arrives here through a Pull Request. |
| `refactor/*` | One branch per refactoring, one Pull Request each. |

Commit messages follow `type: summary` (`refactor:`, `test:`, `docs:`, `ci:`, `chore:`).

## Changelog

### v1.0.0 - 2026-12-06

All changes are behaviour-preserving refactorings (84 tests green after every step).

* **Extract Method** - `_next_player`, `_move_and_ask`, `_award_coin_and_end_turn`; nested conditionals in `roll` and `was_correctly_answered` flattened with guard clauses
* **Replace Magic Number with Symbolic Constant / Rename** - board size, coins to win, question count; `_did_player_win` -> `_no_winner_yet`, parameter `roll` -> `rolled`
* **Replace Conditional with Lookup** - category of a square and question lists chosen by table instead of long `if` chains
* **Extract Class `QuestionDeck`** - question storage and ordering moved out of `Game`
* **Extract Class `Player`** - parallel lists replaced by `Player` objects; coin, penalty-box and win rules moved into the class
* **Extract Class `Board`** - squares, categories and wrap-around moved out of `Game`
* **Introduce Seam** - `Game(output=print)` allows output to be injected and captured
* Added: unit tests per class, 29 characterization tests, 30-game golden master, GitHub Actions CI, baseline analysis and UML diagrams

Known legacy quirks kept on purpose: the `corrent` typo in one message and the 5-player limit.

## Documentation

* [`docs/baseline-analysis.md`](docs/baseline-analysis.md) - code smells and the Fowler refactoring planned for each
* [`docs/design-model.png`](docs/design-model.png) - target UML class diagram (after refactoring)
* [`docs/design-model-before.png`](docs/design-model-before.png) - UML class diagram of the legacy code

## About the original kata

The original kata text and golden master come from LuRsT/trivia_kata; the `upstream` history is
preserved at the beginning of this repository.
