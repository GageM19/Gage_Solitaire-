import pytest 

from solitaire.card import Card
from solitaire.deck import Deck
from solitaire.engine import GameEngine
from solitaire.pile import FOUNDATION, TABLEAU, Pile

def test_card_color_and_label():
    assert Card(10,"hearts").color == "red"
    assert Card(1,"spades").label == "AS"

def test_deck_has_correct_52_cards():
    deck = Deck()
    assert len(deck) == 52
    assert len({c.label for c in deck.cards}) == 52

def test_deal_tableau_shape():
    deck = Deck()
    cols = deck.deal_tableau()
    assert [len(c) for c in cols] == [1, 2, 3, 4, 5, 6, 7]
    assert all(c[-1].face_up and not c[0].face_up or len(c) == 1 for c in cols)
    assert len(deck) == 24

def test_foundation_rules():
    f = Pile(FOUNDATION)
    assert not f.can_accept([Card(2, "hearts")])
    assert f.can_accept([Card(1, "hearts")])
    f.add([Card(1, "hearts", True)])
    assert f.can_accept([Card(2, "hearts")])
    assert not f.can_accept([Card(2, "spades")])

def test_tableau_rules():
    t = Pile(TABLEAU)
    assert t.can_accept([Card(13,"clubs")])
    assert not t.can_accept([Card(12,"clubs")])
    t.add([Card(8,"hearts",True)])
    assert t.can_accept([Card(7,"spades",True)])
    assert not t.can_accept([Card(7,"diamonds")])

def test_new_game_layout():
    e = GameEngine(seed=1)
    assert[len(c.cards) for c in e.tableau] == [1, 2, 3, 4, 5, 6, 7]
    assert len(e.stock.cards) == 24
    assert len(e.waste.cards) == 0

def test_seed_is_consistent():
    a = GameEngine(seed=1)
    b = GameEngine(seed=1)
    assert [c.label for c in a.stock.cards] == [c.label for c in b.stock.cards]

def test_draw_and_recycle_waste():
    e = GameEngine(seed=1)
    for i in range(24):
        assert e.draw_from_stock()
    assert not e.stock.cards and len(e.waste.cards) == 24
    assert e.draw_from_stock()
    assert len(e.stock.cards) == 24 and not e.waste.cards
    assert not any(c.face_up for c in e.stock.cards)

def test_move_flips_new_card():
    e = GameEngine(seed=1)
    src, dst = e.tableau[1], e.tableau[0]
    src.cards[-1] = Card(7,"spades",True)
    dst.cards[-1] = Card(8,"hearts",True)
    assert e.move(src, 1, dst)
    assert src.top.face_up
    assert dst.top.label == "7S"

def test_illegal_move():
    e = GameEngine(seed=1)
    e.tableau[0].cards[-1] = Card(5,"hearts",True)
    e.tableau[1].cards[-1] = Card(9,"spades",True)
    assert not e.move(e.tableau[0], -1, e.tableau[1])

def test_auto_to_foundation_win_check():
    e = GameEngine(seed=1)
    e.tableau[0].cards[-1] = Card(1,"clubs",True)
    assert e.auto_to_foundation(e.tableau[0])
    assert not e.is_won()


