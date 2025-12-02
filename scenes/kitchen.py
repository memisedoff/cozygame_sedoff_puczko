import pygame
import json
from settings import WIDTH, HEIGHT, PALETTE
from engine.scene_manager import Scene
from engine.narrator import Narrator
from scenes.street import StreetScene

class KitchenScene(Scene):
    def __init__(self, manager, state, audio):
        super().__init__(manager)
        self.state = state
        self.audio = audio
        self.font = pygame.font.SysFont("arial", 22)
        self.narrator = Narrator(self.font)

        # Fondo de cocina
        try:
            self.bg = pygame.image.load("assets/images/kitchen_bg.png").convert()
        except Exception:
            self.bg = pygame.Surface((WIDTH, HEIGHT))
            self.bg.fill((245, 237, 230))

        self.bg = pygame.transform.smoothscale(self.bg, (WIDTH, HEIGHT))

        # Cargar guion
        with open("narrative/script.json", "r", encoding="utf-8") as f:
            self.script = json.load(f)

        self.timer = 0
        self.finished_intro = False
        self.lines_played = 0
        self.total_lines = 0

    def on_enter(self):
        intro_lines = self.script.get("kitchen_intro", {}).get("lines", [])
        self.total_lines = len(intro_lines)

        for line in intro_lines:
            self.narrator.say(line)

        try:
            self.audio.play_music("assets/audio/kitchen_theme.mp3", volume=0.4, loop=True)
        except:
            pass

    def handle_event(self, event):
        # Si el narrador necesita click para avanzar, lo maneja él
        pass

    def update(self, dt):
        self.narrator.update(dt)

        # Contar líneas que ya se mostraron (cuando la cola se vacía)
        if not self.narrator.queue and not self.finished_intro:
            self.timer += dt
            if self.timer > 2:
                self.finished_intro = True
                self.manager.replace(StreetScene(self.manager, self.state, self.audio))

    def draw(self):
        surf = self.manager.screen
        surf.blit(self.bg, (0, 0))
        self.narrator.draw(surf)
