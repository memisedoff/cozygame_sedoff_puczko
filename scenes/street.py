import pygame
import random
from settings import WIDTH, HEIGHT, PALETTE
from engine.scene_manager import Scene
from engine.narrator import Narrator
from game.actor import Character
from scenes.bakery import BakeryScene

class StreetScene(Scene):
    def __init__(self, manager, state, audio):
        super().__init__(manager)
        self.state = state
        self.audio = audio
        self.font = pygame.font.SysFont("arial", 22)
        self.narrator = Narrator(self.font)

        # Fondo de la calle
        try:
            self.bg = pygame.image.load("assets/images/street_bg.png").convert()
        except Exception:
            self.bg = pygame.Surface((WIDTH, HEIGHT))
            self.bg.fill((210, 220, 220))
        self.bg = pygame.transform.smoothscale(self.bg, (WIDTH, HEIGHT))

        # Personaje principal
        self.player = Character(WIDTH // 2, HEIGHT - 100)
        self.speed = 250

        # Panes cayendo del cielo
        self.breads = []
        self.spawn_timer = 0
        self.spawn_interval = 1.0  # cada segundo cae un pan
        self.fall_speed = 180
        self.collected = 0

        # Imagen del pan
        try:
            self.bread_img = pygame.image.load("assets/images/bread.png").convert_alpha()
            self.bread_img = pygame.transform.smoothscale(self.bread_img, (40, 40))
        except Exception:
            self.bread_img = None

        # Diálogo inicial
        self.narrator.say("Narrador: ¡El pan cae del cielo! Recolecta 10 panes para llegar a la panadería.")

    def on_enter(self):
        # Música de fondo de la calle
        try:
            self.audio.play_music("assets/audio/street_theme.mp3", volume=0.4, loop=True)
        except:
            pass

    def handle_event(self, event):
        # No hay interacción directa (solo movimiento con teclas)
        pass

    def update(self, dt):
        keys = pygame.key.get_pressed()

        # Movimiento lateral
        if keys[pygame.K_LEFT]:
            self.player.pos.x -= self.speed * dt
        if keys[pygame.K_RIGHT]:
            self.player.pos.x += self.speed * dt

        # Mantener dentro de los límites de pantalla
        self.player.pos.x = max(32, min(WIDTH - 32, self.player.pos.x))

        # Generar nuevos panes
        self.spawn_timer += dt
        if self.spawn_timer >= self.spawn_interval:
            self.spawn_timer = 0
            x = random.randint(40, WIDTH - 40)
            rect = pygame.Rect(x, -40, 40, 40)
            self.breads.append(rect)

        # Actualizar caída y colisiones
        player_rect = pygame.Rect(int(self.player.pos.x - 20), int(self.player.pos.y - 20), 40, 40)
        for bread in self.breads[:]:
            bread.y += self.fall_speed * dt

            if bread.colliderect(player_rect):
                self.breads.remove(bread)
                self.collected += 1
            elif bread.y > HEIGHT:
                self.breads.remove(bread)

        # Si juntó los 10 panes → cambia de escena
        if self.collected >= 10:
            self.narrator.say("Narrador: ¡Misión cumplida!")
            self.manager.replace(BakeryScene(self.manager, self.state, self.audio))

        self.narrator.update(dt)

    def draw(self):
        surf = self.manager.screen
        surf.blit(self.bg, (0, 0))

        # Dibujar panes cayendo
        for bread in self.breads:
            if self.bread_img:
                surf.blit(self.bread_img, bread.topleft)
            else:
                pygame.draw.rect(surf, (220, 180, 120), bread)

        # Dibujar al personaje
        self.player.draw(surf)

        # HUD y narrador
        text = self.font.render(f"Panes recolectados: {self.collected}/10", True, PALETTE["ink"])
        surf.blit(text, (20, 20))
        self.narrator.draw(surf)
