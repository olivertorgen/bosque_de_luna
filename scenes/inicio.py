# scenes/inicio.py
import pygame
from .scene_base import SceneBase
from settings import IMG_DIR
import os

class SceneInicio(SceneBase):
    def __init__(self, engine):
        super().__init__(engine)
        bg_path = os.path.join(IMG_DIR, "backgrounds", "claro_dormido.png")
        self.bg = pygame.image.load(bg_path).convert() if os.path.exists(bg_path) else None
        self.options = [
            ("Tocar la flor", self.tocar_flor),
            ("Patear la rama", self.patear_rama),
            ("Escuchar a los pájaros", self.escuchar_pajaros)
        ]

    def handle_event(self, event):
        if event.type == pygame.MOUSEBUTTONDOWN:
            mx, my = event.pos
            # opción simple: botones en la parte baja
            h = 40
            for i, (txt, func) in enumerate(self.options):
                rect = pygame.Rect(50 + i*320, 480, 280, h)
                if rect.collidepoint(mx, my):
                    func()

    def tocar_flor(self):
        self.state.change_harmony(10)
        self.engine.change_scene("sendero")

    def patear_rama(self):
        self.state.change_chaos(5)
        self.engine.change_scene("sendero")

    def escuchar_pajaros(self):
        self.state.change_harmony(5)
        # evento aleatorio: si ocurre, + pista
        if self.state.probability_event(30):
            self.state.inventory['pista'] = True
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
        # Draw stats
        h_txt = self.font.render(f"Armonía: {self.state.harmony}", True, (60,60,60))
        c_txt = self.font.render(f"Caos: {self.state.chaos}", True, (60,60,60))
        surface.blit(h_txt, (20, 20))
        surface.blit(c_txt, (20, 50))
