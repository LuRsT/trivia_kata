class Board:
    """A ring of squares; each square belongs to one question category."""

    SIZE = 12
    CATEGORIES = ('Pop', 'Science', 'Sports', 'Rock')  # squares cycle through these in order

    def category_at(self, place):
        return self.CATEGORIES[place % len(self.CATEGORIES)]

    def advance(self, place, steps):
        """Square reached after moving `steps` forward from `place` (wraps past the last square)."""
        place = place + steps
        if place >= self.SIZE:
            place = place - self.SIZE
        return place
