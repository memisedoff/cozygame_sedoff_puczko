import pygame
import json
from settings import WIDTH, HEIGHT, PALETTE
from engine.scene_manager import Scene
from engine.narrator import Narrator

class BakeryScene(Scene):
    def __init__(self, manager, state, audio):
        super().__init__(manager)
        self.state = state
        self.audio = audio
        self.font = pygame.font.SysFont("arial", 22)
        self.narrator = Narrator(self.font)

        # Fondo de panadería
        try:
            self.bg = pygame.image.load("assets/images/bakery_bg.png").convert()
        except Exception:
            self.bg = pygame.Surface((WIDTH, HEIGHT))
            self.bg.fill((250, 238, 220))  # cálido

        self.bg = pygame.transform.smoothscale(self.bg, (WIDTH, HEIGHT))
        self.timer = 0
        self.end_shown = False

        # Cargar guion
        with open("narrative/script.json", "r", encoding="utf-8") as f:
            self.script = json.load(f)

    def on_enter(self):
        lines = self.script.get("bakery_intro", {}).get("lines", [])
        for line in lines:
            self.narrator.say(line)

        # Música alegre o final
        try:
            self.audio.play_music("assets/audio/bakery_theme.mp3", volume=0.5, loop=True)
        except:
            pass

    def handle_event(self, event):
        pass

    def update(self, dt):
        self.narrator.update(dt)
        # Final del juego: cuando termina el diálogo, se queda fija
        if not self.narrator.queue and not self.end_shown:
            self.end_shown = True
            self.timer += dt

    def draw(self):
        surf = self.manager.screen
        surf.blit(self.bg, (0, 0))
        self.narrator.draw(surf)
