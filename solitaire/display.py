"""pygame display gui for solitaire game"""

import pygame

CARD_W, CARD_H, MARGIN = 80, 120, 10
WIDTH = 7 * (CARD_W + MARGIN) + MARGIN
HEIGHT = 700
TOP_Y, TABLEAU_Y = 20, 170
DOWN_STEP, UP_STEP = 20, 30
GREEN, WHITE = (34,110,60), (250,250,250)
COLORS = {"red": (200,0,0), "black": (0,0,0)}

class Display:
    """Game board display and user mouse position"""

    def __init__(self,engine):
        self.engine = engine
        self.drag = None
        self.screen = pygame.display.set_mode((WIDTH, HEIGHT))
        pygame.display.set_caption("Solitaire")
        self.font = pygame.font.SysFont("Arial", 20, bold=True)
        self.big_font = pygame.font.SysFont("Arial", 40, bold=True)
        self.origins = {}
        for i, pile in enumerate(engine.tableau):
            self.origins[id(pile)] = (self.col_x(i), TABLEAU_Y)
        self.origins[id(engine.stock)] = (self.col_x(0), TOP_Y)
        self.origins[id(engine.waste)] = (self.col_x(1), TOP_Y)
        for i, pile in enumerate(engine.foundations):
            self.origins[id(pile)] = (self.col_x(3 + i), TOP_Y)

    @staticmethod
    def col_x(col):
        """returns x position of column"""
        return MARGIN + col * (CARD_W + MARGIN)

    def card_pos(self,pile, index):
        """returns x,y position of card in pile"""
        x, y = self.origins[id(pile)]
        if pile.kind == "tableau":
            for card in pile.cards[:index]:
                y += UP_STEP if card.face_up else DOWN_STEP
        return x, y

    def hit_test(self,pos):
        """returns pile and index of card at position otherise returns None"""
        for pile in self.engine.all_piles():
            for i in range(len(pile.cards)-1, -1, -1):
                x,y = self.card_pos(pile,i)
                if pygame.Rect(x,y,CARD_W,CARD_H).collidepoint(pos):
                    return pile, i
            x,y = self.origins[id(pile)]
            if not pile.cards and pygame.Rect(x,y,CARD_W,CARD_H).collidepoint(pos):
                return pile, 0
        return None

    def pile_at(self,pos):
        """returns pile at position to ne used as drop target"""
        for pile in self.engine.all_piles():
            x,y = self.origins[id(pile)]
            last_y = self.card_pos(pile,max(len(pile.cards) -1, 0))[1]
            if pygame.Rect(x,y,CARD_W,last_y - y + CARD_H).collidepoint(pos):
                return pile
        return None

    def draw_card(self,card,x,y):
        """draws card at position"""
        rect = pygame.Rect(x,y,CARD_W,CARD_H)
        if card.face_up:
            pygame.draw.rect(self.screen,WHITE,rect,border_radius = 8)
            text = self.font.render(card.label, True, COLORS[card.color])
            self.screen.blit(text, (x + 8, y + 6))
        else:
            pygame.draw.rect(self.screen, (40,70,160),rect,border_radius = 8)
            pygame.draw.rect(self.screen,WHITE, rect.inflate(-12,-12),2, border_radius = 6)
        pygame.draw.rect(self.screen, (0,0,0), rect, 2, border_radius = 8)

    def render(self):
        """drawsn the game board and the cards being dragged"""
        self.screen.fill(GREEN)
        for pile in self.engine.all_piles():
            for pile in self.engine.all_piles():
                x,y = self.origins[id(pile)]
                pygame.draw.rect(self.screen, (20,80,40),(x,y,CARD_W,CARD_H), 2, border_radius = 8)
                cards = pile.cards
                if self.drag and self.drag.src is pile:
                    cards = cards[:self.drag.index]
                visible = cards if pile.kind == "tableau" else cards[-1:]
                start = len(cards) - len(visible)
                for i, card in enumerate(visible):
                    self.draw_card(card, *self.card_pos(pile, start + i))
            if self.drag:
                for i, card in enumerate(self.drag.cards):
                    self.draw_card(card,self.drag.pos[0] - self.drag.offset[0], self.drag.pos[1] - self.drag.offset[1] + i * UP_STEP)
            status = f"Moves: {self.engine.moves} N = New Game Right Click = to foundaton"
            self.screen.blit(self.font.render(status, True, WHITE), (MARGIN, HEIGHT -40))
            if self.engine.is_won():
                msg = self.big_font.render("YOU WIN!", True, (255,255,0))
                self.screen.blit(msg,msg.get_rect(center = (WIDTH // 2, HEIGHT // 2)))
            pygame.display.flip()
