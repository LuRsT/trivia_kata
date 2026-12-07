# Baseline analysis - Trivia Game (Group 8)

Legacy code: `trivia.py` from [LuRsT/trivia_kata](https://github.com/LuRsT/trivia_kata), 1 class, ~140 lines.

## 1. Safety net (characterization tests)

All of these pass on the untouched legacy code and must pass after **every** refactoring commit.

| Test file | What it pins down |
|-----------|-------------------|
| `tests/test_characterization.py` | 29 checks of the public behaviour: adding players, dice moves and board wrap-around, the category of all 12 squares, question order, coins, turn rotation, penalty-box rules, winning at 6 coins, the 5-player limit |
| `tests/test_golden_master.py` | 30 complete random games (10 seeds x 2/3/5 players) compared character-by-character with output recorded from the legacy code (`tests/golden/`), plus the kata's original `golden.txt` |
| `tests/test_trivia.py` | the kata's placeholder test (fixed: it expected 2 players after one `add`) |

Run: `python3 -m pytest -q` (60 tests).

### Legacy quirks that are deliberately preserved

External behaviour must not change, so these stay (they are documented, not fixed):

* the message `Answer was corrent!!!!` (typo) is printed for a normal correct answer, while the penalty-box path prints `Answer was correct!!!!`;
* only **5** players fit: the bookkeeping lists have 6 slots but are indexed `1..n`, so the 6th `add()` raises `IndexError`;
* `was_correctly_answered()` / `wrong_answer()` return `True` while the game goes on and `False` once somebody wins (the opposite of what `_did_player_win` suggests).

## 2. Code smells and planned refactorings

| # | Code smell | Where in `trivia.py` | Fowler refactoring | Planned branch |
|---|-----------|----------------------|--------------------|----------------|
| 1 | **Duplicated Code** - the "move, print location, ask question" block exists twice in `roll()`; "add coin + print" twice and "next player" four times | `roll`, `was_correctly_answered`, `wrong_answer` | **Extract Method** (`_move_and_ask`, `_award_coin`, `_next_player`) | `refactor/extract-method` |
| 2 | **Long Method / nested conditionals** - `was_correctly_answered` has 3 levels of `if` with near-identical branches | `was_correctly_answered`, `roll` | **Decompose Conditional**, **Replace Nested Conditional with Guard Clauses** | `refactor/extract-method` |
| 3 | **Magic Numbers** - `6`, `11`, `12`, `50` with no name | `__init__`, `roll`, `_did_player_win` | **Replace Magic Number with Symbolic Constant** | `refactor/magic-numbers-and-names` |
| 4 | **Misleading Names** - `_did_player_win` returns *not* won; parameter `roll` hides method `roll` | `_did_player_win`, `roll` | **Rename Method**, **Rename Variable** | `refactor/magic-numbers-and-names` |
| 5 | **Switch Statements** - ten `if`s map a square to a category, four `if`s pick a question list | `_current_category`, `_ask_question` | **Replace Conditional with Lookup** (table / dict) | `refactor/replace-conditional-with-lookup` |
| 6 | **Large Class / Divergent Change** - `Game` owns questions, board, players, scoring and turn order | whole class | **Extract Class** `QuestionDeck`, then `Board` | `refactor/extract-class-question-deck`, `refactor/extract-class-board` |
| 7 | **Data Clumps / Parallel Arrays + Primitive Obsession** - `players`, `places`, `purses`, `in_penalty_box` are index-linked lists; `in_penalty_box` mixes `0` and `False` | `__init__`, `add` | **Replace Data Value with Object / Extract Class** `Player`, **Move Method** | `refactor/extract-class-player` |
| 8 | **Hard-wired dependency (no seam)** - every method calls `print()` directly, so output cannot be injected or captured without redirecting stdout | all methods | **Introduce Seam** (inject the output function, **Parameterize Constructor**) | `refactor/introduce-output-seam` |

## 3. Target design

* UML of the legacy code: [`design-model-before.png`](design-model-before.png)
* **UML of the target design:** [`design-model.png`](design-model.png) (sources in `docs/diagrams/*.dot`)

`Game` stays the public facade (`add`, `roll`, `was_correctly_answered`, `wrong_answer`, `is_playable`)
and only coordinates. It owns a list of `Player` objects, one `Board` (squares and categories),
one `QuestionDeck` (questions per category) and an injectable output function.

## 4. Refactoring order

Branches are stacked in this order, each one merged into `develop` by its own Pull Request:

1. `refactor/extract-method`
2. `refactor/magic-numbers-and-names`
3. `refactor/replace-conditional-with-lookup`
4. `refactor/extract-class-question-deck`
5. `refactor/extract-class-player`
6. `refactor/extract-class-board`
7. `refactor/introduce-output-seam`
8. `docs/changelog-and-release-notes`
