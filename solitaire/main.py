"""creates engine,display, and input handler and runs the game loop"""
import pygame

from solitaire.display import Display
from solitaire.engine import GameEngine
from solitaire.inputhandler import InputHandler

def run():
    """Starts game window and runs game loop"""
    pygame.init()
    engine = GameEngine()
    display = Display(engine)
    handler = InputHandler(engine, display)
    clock = pygame.time.Clock()
    running = True
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            else:
                handler.handle_event(event)
        display.render()
        clock.tick(60)
    pygame.quit()

if __name__ == "__main__":
    run()
