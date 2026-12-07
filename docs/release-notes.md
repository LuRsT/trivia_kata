# Trivia Game v1.0.0 - refactored release

Refactoring of the legacy Trivia kata (Group 8). **External behaviour is unchanged**: 84 automated
tests, including a 30-game golden master recorded from the legacy code, pass on every commit.

## Refactorings (one Pull Request each)

| PR | Branch | Smell | Technique |
|----|--------|-------|-----------|
| #1 | `refactor/extract-method` | Duplicated code, long method, nested conditionals | Extract Method, Replace Nested Conditional with Guard Clauses |
| #2 | `refactor/magic-numbers-and-names` | Magic numbers, misleading names | Replace Magic Number with Symbolic Constant, Rename Method / Variable |
| #3 | `refactor/replace-conditional-with-lookup` | Switch statements (`if` chains) | Replace Conditional with Lookup |
| #4 | `refactor/extract-class-question-deck` | Large class | Extract Class `QuestionDeck` |
| #5 | `refactor/extract-class-player` | Parallel arrays, primitive obsession | Extract Class `Player`, Move Method |
| #6 | `refactor/extract-class-board` | Large class | Extract Class `Board` |
| #7 | `refactor/introduce-output-seam` | Hard-wired `print()` | Introduce Seam / Parameterize Constructor |
| #8 | `docs/changelog-and-release-notes` | - | Documentation |

## Result

* `Game` is no longer a God Class: it only coordinates turns and delegates to `Player`, `Board` and `QuestionDeck`.
* Output can be injected: `Game(output=my_function)`.
* Added docs: `docs/baseline-analysis.md`, UML before/after (`docs/design-model*.png`).

## Preserved legacy quirks

* `Answer was corrent!!!!` (typo) for normal correct answers.
* At most 5 players (`add()` raises `IndexError` for the 6th).
