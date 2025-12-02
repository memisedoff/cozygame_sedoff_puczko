import pygame
import json
from settings import WIDTH, HEIGHT, PALETTE
from engine.scene_manager import Scene
from engine.narrator import Narrator
from scenes.ending import EndingScene
from game.actor import Character, NPC

class ForestScene(Scene):
    def __init__(self, manager, state, audio):
        super().__init__(manager)
        self.state = state
        self.audio = audio
        self.font = pygame.font.SysFont("arial", 22)
        self.narrator = Narrator(self.font)

        # Fondo panorámico
        try:
            self.bg = pygame.image.load("assets/images/forest_bg.png").convert()
        except Exception:
            self.bg = pygame.Surface((WIDTH, HEIGHT))
            self.bg.fill((224, 235, 228))
        self.bg = pygame.transform.smoothscale(self.bg, (1920, HEIGHT))
        self.camera_x = 0

        # Personajes
        self.player = Character(WIDTH // 2 - 120, HEIGHT - 110)
        self.npc = NPC(WIDTH // 2 + 140, HEIGHT - 120, name="guía")

        # Física
        self.vel_y = 0
        self.on_ground = True
        self.gravity = 1000
        self.speed = 200

        # Hotspots
        self.glitter = pygame.Rect(WIDTH // 2 - 50, HEIGHT // 2 - 20, 40, 40)
        self.exit_zone = pygame.Rect(WIDTH - 84, HEIGHT - 100, 60, 60)

        # Imágenes opcionales
        try:
            self.glitter_img = pygame.image.load("assets/images/forest_glitter.png").convert_alpha()
        except Exception:
            self.glitter_img = None
        try:
            img = pygame.image.load("assets/images/exit_icon.png").convert_alpha()
            self.exit_img = pygame.transform.smoothscale(img, (self.exit_zone.w, self.exit_zone.h))
        except Exception:
            self.exit_img = None

        # Guion
        with open("narrative/script.json", "r", encoding="utf-8") as f:
            self.script = json.load(f)

    def on_enter(self):
        for line in self.script["forest_intro"]["lines"]:
            self.narrator.say(line)

    def handle_event(self, event):
        # Ya no usamos clics
        pass

    def update(self, dt):
        keys = pygame.key.get_pressed()

        # Movimiento lateral
        if keys[pygame.K_LEFT]:
            self.player.pos.x -= self.speed * dt
        if keys[pygame.K_RIGHT]:
            self.player.pos.x += self.speed * dt

        # Salto
        if keys[pygame.K_SPACE] and self.on_ground:
            self.vel_y = -500
            self.on_ground = False

        # Gravedad
        self.vel_y += self.gravity * dt
        self.player.pos.y += self.vel_y * dt

        # Suelo
        ground_y = HEIGHT - 100
        if self.player.pos.y >= ground_y - 32:  # 32 = mitad del sprite (64x64)
            self.player.pos.y = ground_y - 32
            self.vel_y = 0
            self.on_ground = True

        # Límites del mundo
        if self.player.pos.x < 32:
            self.player.pos.x = 32
        if self.player.pos.x > 1920 - 32:
            self.player.pos.x = 1920 - 32

        # Cámara centrada
        self.camera_x = max(0, min(self.player.pos.x - WIDTH // 2, 1920 - WIDTH))

        # Rect temporal para colisiones
        player_rect = pygame.Rect(int(self.player.pos.x - 32), int(self.player.pos.y - 32), 64, 64)

        # Interacciones
        if player_rect.colliderect(self.glitter):
    # verificamos directamente si la bandera existe
            vio_mariposa = getattr(self.state, "flags", {}).get("vio_mariposa", False)
            if not vio_mariposa:
                self.state.add("bondad", 1)
                self.state.set_flag("vio_mariposa", True)
                self.narrator.say(self.script["kind_choice"]["good"])


        elif player_rect.colliderect(self.npc.rect):
            self.state.add("curiosidad", 1)
            self.narrator.say("Narrador: El guía susurra un atajo entre los árboles.")

        elif player_rect.colliderect(self.exit_zone):
            self.manager.replace(EndingScene(self.manager, self.state, self.audio))

        self.narrator.update(dt)

    def draw(self):
        surf = self.manager.screen
        surf.blit(self.bg, (-self.camera_x, 0))

        if self.glitter_img:
            r = self.glitter_img.get_rect(center=self.glitter.center)
            surf.blit(self.glitter_img, r)

        if self.exit_img:
            surf.blit(self.exit_img, self.exit_zone.topleft)

        self.npc.draw(surf)
        self.player.draw(surf)

        tip = self.font.render("← → para moverte | Espacio para saltar", True, PALETTE["ink"])
        surf.blit(tip, (20, 20))
        self.narrator.draw(surf)
