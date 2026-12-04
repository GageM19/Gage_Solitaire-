"""Card model: rank, suit, and face up/ down state. """

SUITS = ("hearts","diamonds","clubs","spades")
RANK_LABELS = {1: "A", 11: "J", 12: "Q", 13: "K"}

class Card:
    """Indiviual cards

    Args:
        rank: 1 through 13.
        suit: hears, diamonds, clubs, spades
        face_up: card visablility """

    def __init__(self,rank,suit,face_up=False):
        if not 1 <= rank <= 13:
            raise ValueError ("rank must be between 1 and 13")
        if suit not in SUITS:
            raise ValueError ("Suit must be valid")
        self.rank = rank
        self.suit = suit
        self.face_up = face_up

    @property
    def color(self):
        """return red for hearts and diamonds, sets rest to black"""
        return "red" if self.suit in ("hearts","diamonds") else "black"

    @property
    def label(self):
        """sets lable for cards like 10H for 10 of hearts ect."""
        return f"{RANK_LABELS.get(self.rank,self.rank)}{self.suit[0].upper()}"

    def flip(self):
        """flips card face up/down"""
        self.face_up = not self.face_up

    def __repr__(self):
        return f"Card({self.label}, {'up' if self.face_up else 'down'})"