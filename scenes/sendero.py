# scenes/sendero.py
import pygame
from .scene_base import SceneBase
from settings import IMG_DIR
import os

class SceneSendero(SceneBase):
    def __init__(self, engine):
        super().__init__(engine)
        bg_path = os.path.join(IMG_DIR, "backgrounds", "sendero_menta.png")
        self.bg = pygame.image.load(bg_path).convert() if os.path.exists(bg_path) else None
        self.options = [
            ("Camino Menta", self.camino_menta),
            ("Camino Ciruela", self.camino_ciruela),
            ("Volver al Claro", self.volver)
        ]

    def camino_menta(self):
        # Si armonía alta, criatura amable
        if self.state.harmony > 50 and self.state.probability_event(70):
            self.state.inventory['criatura_amiga'] = True
        self.engine.change_scene("rio")

    def camino_ciruela(self):
        # más riesgo: provoca caos si no tiene armonía
        if self.state.chaos > 40 and self.state.probability_event(50):
            self.state.change_chaos(10)
        else:
            self.state.change_harmony(5)
        self.engine.change_scene("rio")

    def volver(self):
        self.engine.change_scene("inicio")

    def draw(self, surface):
        super().draw(surface)
        if self.bg:
            surface.blit(pygame.transform.scale(self.bg, surface.get_size()), (0,0))
        y = 480
        for i, (txt, _) in enumerate(self.options):
            rect = pygame.Rect(50 + i*320, y, 280, 40)
            pygame.draw.rect(surface, (255,255,255), rect, border_radius=8)
            label = self.font.render(txt, True, (40,40,40))
            surface.blit(label, (rect.x+12, rect.y+8))
        # stats
        h_txt = self.font.render(f"Armonía: {self.state.harmony}", True, (60,60,60))
        c_txt = self.font.render(f"Caos: {self.state.chaos}", True, (60,60,60))
        surface.blit(h_txt, (20, 20))
        surface.blit(c_txt, (20, 50))
