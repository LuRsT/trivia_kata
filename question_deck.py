from collections import deque


class QuestionDeck:
    """Holds the not-yet-asked questions of every category."""

    QUESTIONS_PER_CATEGORY = 50

    def __init__(self, categories):
        self._questions = {
            category: deque(
                "%s Question %s" % (category, i)
                for i in range(self.QUESTIONS_PER_CATEGORY)
            )
            for category in categories
        }

    def next_question(self, category):
        """Remove and return the next question of `category` (IndexError when used up)."""
        return self._questions[category].popleft()
