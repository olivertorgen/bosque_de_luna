# scenes/scene_base.py
import pygame
from settings import FONT

class SceneBase:
    def __init__(self, engine):
        self.engine = engine
        self.state = engine.state
        self.font = pygame.font.Font(FONT, 20)

    def handle_event(self, event):
        pass

    def update(self, dt):
        pass

    def draw(self, surface):
        surface.fill((230, 230, 240))  # fondo temporal
