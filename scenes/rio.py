# scenes/rio.py
import pygame
from .scene_base import SceneBase
from settings import IMG_DIR
import os

class SceneRio(SceneBase):
    def __init__(self, engine):
        super().__init__(engine)
        bg_path = os.path.join(IMG_DIR, "backgrounds", "rio_susurrante.png")
        self.bg = pygame.image.load(bg_path).convert() if os.path.exists(bg_path) else None
        self.options = [
            ("Reparar el puente", self.reparar),
            ("Saltar por encima", self.saltar),
            ("Ignorar", self.ignorar)
        ]

    def reparar(self):
        self.state.change_harmony(15)
        self.engine.change_scene("arbol")  # escena final (puede crearse)

    def saltar(self):
        # probabilidad de fallar mayor si caos alto
        base = 80
        success = self.state.probability_event(base)
        if success:
            self.state.change_harmony(5)
            self.engine.change_scene("arbol")
        else:
            self.state.change_chaos(10)
            self.engine.change_scene("sendero")

    def ignorar(self):
        self.state.change_chaos(10)
        self.engine.change_scene("sendero")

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
        h_txt = self.font.render(f"Armonía: {self.state.harmony}", True, (60,60,60))
        c_txt = self.font.render(f"Caos: {self.state.chaos}", True, (60,60,60))
        surface.blit(h_txt, (20, 20))
        surface.blit(c_txt, (20, 50))
