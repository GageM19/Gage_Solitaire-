"""Card piles with the respective movement rules """

STOCK, WASTE, TABLEAU, FOUNDATION = "stock","waste","tableau","foundation"

class Pile:
    def __init__(self,kind):
        self.kind = kind
        self.cards = []

    @property
    def top(self):
        """determaines top card or empty slot"""
        return self.cards[-1] if self.cards else None

    def add(self,cards):
        """allows placement of list of cards on top of a pile """
        self.cards.extend(cards)

    def remove_from(self,index):
        """removes cards from pile"""
        removed = self.cards[index:]
        del self.cards[index:]
        return removed

    def can_accept(self,cards):
        """returns true if pile is able to accept selected cards"""
        if not cards:
            return False
        first = cards[0]
        if self.kind == FOUNDATION:
            if len(cards) != 1:
                return False
            if self.top is None:
                return first.rank == 1
            return first.suit == self.top.suit and first.rank == self.top.rank + 1
        if self.kind == TABLEAU:
            if self.top is None:
                return first.rank == 13
            return (self.top.face_up and first.color != self.top.color and first.rank == self.top.rank -1)
        return False
        