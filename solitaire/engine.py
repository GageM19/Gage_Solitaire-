"""Game state and rules for basic Klondike Solitaire. """

import random

from solitaire.deck import Deck
from solitaire.pile import FOUNDATION, STOCK, TABLEAU, WASTE, Pile

class GameEngine:
    """Holds piles and enforces game rules.

    Args:
        seed: you can add a seed for a repeated shuffle. """

    def __init__(self,seed=None):
        self.stock = Pile(STOCK)
        self.waste = Pile(WASTE)
        self.foundations = [Pile(FOUNDATION) for i in range(4)]
        self.tableau = [Pile(TABLEAU) for i in range(7)]
        self.moves = 0
        self.new_game(seed)

    def all_piles(self):
        """All piles in the game """
        return [self.stock, self.waste, *self.foundations, *self.tableau]

    def new_game(self, seed = None):
        """ Resets piles and starts a new game """
        for pile in self.all_piles():
            pile.cards.clear()
        self.moves = 0
        deck = Deck()
        deck.shuffle(random.Random(seed))
        for pile, column in zip(self.tableau,deck.deal_tableau()):
            pile.add(column)
        self.stock.add(deck.cards)

    def draw_from_stock(self):
        """Flips card to waste. if stock is empty recycles waste."""
        if self.stock.cards:
            card = self.stock.cards.pop()
            card.face_up = True
            self.waste.add([card])
            return True
        if self.waste.cards:
            recycled = self.waste.remove_from(0)[::-1]
            for card in recycled:
                card.face_up = False
            self.stock.add(recycled)
            return True
        return False

    def can_pick(self,pile,index):
        """Return True if the card at index can be moved """
        if pile.kind == STOCK or not 0 <= index < len(pile.cards):
            return False
        if not pile.cards[index].face_up:
            return False
        if pile.kind in (WASTE,FOUNDATION):
            return index == len(pile.cards) -1
        return True

    def move(self, src, index, dst):
        """Moves card to destination if move is legal"""
        if src is dst or not self.can_pick(src,index):
            return False
        if not  dst.can_accept(src.cards[index:]):
            return False
        dst.add(src.remove_from(index))
        if src.kind == TABLEAU and src.top and not src.top.face_up:
            src.top.face_up = True
        self.moves += 1
        return True

    def auto_to_foundation(self,pile):
        """sends top card of pile to foundation"""
        index = len(pile.cards) -1
        return any(self.move(pile,index,f) for f in self.foundations)

    def is_won(self):
        """True when all cards are in the foundations"""
        return sum(len(f.cards) for f in self.foundations) == 52

    
        
