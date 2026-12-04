"""Deck of the 52 playing cards. shuffle, draw, and deal functions"""
import random

from solitaire.card import SUITS, Card

class Deck:
    """Builds 52 card deck """

    def __init__(self):
        self.cards = [Card(r,s) for s in SUITS for r in range(1,14)]

    def __len__(self):
        return len(self.cards)

    def shuffle(self,rng=None):
        """Shuffler that can also pass a seeded number for repeatable game"""
        (rng or random).shuffle(self.cards)

    def draw(self):
        """removes card from top of deck if available, returns None if empty"""
        return self.cards.pop() if self.cards else None

    def deal_tableau(self):
        """deals seven columns going from 1 to 7 card stacks with the last card being face up."""
        columns = []
        for i in range(7):
            column = [self.draw() for j in range (i+1)]
            column[-1].face_up = True
            columns.append(column)
        return columns