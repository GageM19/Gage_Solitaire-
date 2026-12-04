"""handles mouse and keyboard inputs for the game using pygame"""

from dataclasses import dataclass
import pygame

@dataclass
class Drag:
    """holds info about card being dragged"""
    src: object
    index: int
    cards: list
    offset: tuple
    pos: tuple

class InputHandler:
    """handles the clicking, dragging, dropping, and keyboard inputs for the game"""
    def __init__(self,engine, display):
        self.engine = engine
        self.display = display

    def handle_event(self,event):
        """proceeses pygame event"""
        d = self.display
        if event.type == pygame.MOUSEBUTTONDOWN:
            hit = d.hit_test(event.pos)
            print(event.button,event.pos,hit)
            if not hit:
                return
            pile, index = hit
            if pile.kind == "stock":
                if event.button == 1:
                    self.engine.draw_from_stock()
            elif event.button == 3:
                self.engine.auto_to_foundation(pile)
            elif event.button == 1 and self.engine.can_pick(pile,index):
                x,y = d.card_pos(pile, index)
                d.drag = Drag(pile,index,pile.cards[index:], (event.pos[0] -x, event.pos[1] - y), event.pos)
        elif event.type == pygame.MOUSEMOTION and d.drag:
            d.drag.pos = event.pos
        elif event.type == pygame.MOUSEBUTTONUP and event.button == 1 and d.drag:
            target = d.pile_at(event.pos)
            if target:
                self.engine.move(d.drag.src,d.drag.index,target)
            d.drag = None
        elif event.type == pygame.KEYDOWN and event.key == pygame.K_n:
            self.engine.new_game()
            d.drag = None    
    