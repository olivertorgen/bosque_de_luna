# settings.py
WIDTH = 1024
HEIGHT = 576
FPS = 60

# Stats
MAX_STAT = 100
MIN_STAT = 0

# Initial values
START_HARMONY = 50
START_CHAOS = 10

# Paths
ASSETS_DIR = "assets"
IMG_DIR = f"{ASSETS_DIR}/images"
AUDIO_DIR = f"{ASSETS_DIR}/audio"
FONT = f"{ASSETS_DIR}/fonts/Inter-Regular.ttf"

# game/state.py
from dataclasses import dataclass
import random
from settings import MAX_STAT, MIN_STAT

@dataclass
class GameState:
    harmony: int = 50
    chaos: int = 10
    scene: str = "inicio"
    inventory: dict = None
    history: list = None

    def __post_init__(self):
        if self.inventory is None:
            self.inventory = {}
        if self.history is None:
            self.history = []

    def change_harmony(self, delta):
        self.harmony = max(MIN_STAT, min(MAX_STAT, self.harmony + delta))
        self.history.append(("harmony", delta))

    def change_chaos(self, delta):
        self.chaos = max(MIN_STAT, min(MAX_STAT, self.chaos + delta))
        self.history.append(("chaos", delta))

    def probability_event(self, base_chance):
        """
        base_chance: base percentage 0-100
        modifies it according to harmony/chaos:
        more harmony increases friendly events; more chaos increases chaotic events.
        Return True if event occurs.
        """
        # Example influence: harmony adds up to +20% when harmony=100, chaos subtracts up to -20%
        harmony_influence = (self.harmony - 50) * 0.4  # range -20..+20
        chaos_influence = (self.chaos - 50) * -0.4     # chaos reduces friendly events
        modified = base_chance + harmony_influence + chaos_influence
        modified = max(0, min(100, modified))
        roll = random.uniform(0, 100)
        return roll <= modified

    def to_dict(self):
        return {
            "harmony": self.harmony,
            "chaos": self.chaos,
            "scene": self.scene,
            "inventory": self.inventory,
            "history": self.history
        }

# engine/core.py
import pygame
from settings import WIDTH, HEIGHT, FPS, FONT, IMG_DIR
from game.state import GameState
import scenes.inicio as inicio
import scenes.sendero as sendero
import scenes.rio as rio

SCENES = {
    "inicio": inicio.SceneInicio,
    "sendero": sendero.SceneSendero,
    "rio": rio.SceneRio
}

class Engine:
    def __init__(self):
        pygame.init()
        self.screen = pygame.display.set_mode((WIDTH, HEIGHT))
        pygame.display.set_caption("Bosque de Luna")
        self.clock = pygame.time.Clock()
        self.state = GameState()
        self.current_scene = SCENES[self.state.scene](self)

    def change_scene(self, scene_name):
        self.state.scene = scene_name
        self.current_scene = SCENES[scene_name](self)

    def run(self):
        running = True
        while running:
            dt = self.clock.tick(FPS)
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    running = False
                self.current_scene.handle_event(event)
            self.current_scene.update(dt)
            self.current_scene.draw(self.screen)
            pygame.display.flip()
        pygame.quit()