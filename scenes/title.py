import pygame
from settings import WIDTH, HEIGHT, PALETTE
from engine.audio import AudioManager

class TitleScene:
    def __init__(self, manager):
        self.manager = manager
        self.screen = manager.screen




        # Fondo plano cozy (podés cambiar por imagen si querés)
        self.bg = pygame.Surface((WIDTH, HEIGHT))
        self.bg.fill(PALETTE["bg"])

        # Fuentes (elegí una manuscrita suave)
        self.font_title = pygame.font.SysFont("Comic Sans MS", 72)
        self.font_sub = pygame.font.SysFont("Comic Sans MS", 28)


        # Texto título
        self.title_surf = self.font_title.render("Pequeña Fortuna", True, PALETTE["ink"])
        self.title_rect = self.title_surf.get_rect(center=(WIDTH//2, HEIGHT//2 - 80))

        # Botón
        self.button_text = self.font_sub.render("Comenzar", True, PALETTE["white"])
        self.button_rect = pygame.Rect(0, 0, 220, 60)
        self.button_rect.center = (WIDTH//2, HEIGHT//2 + 60)

        # Música ambiental usando el motor del profe
        self.audio = AudioManager()
        self.audio.play_music("assets/audio/intro_theme.mp3", volume=0.4, loop=True)

        self.hover = False

    def handle_event(self, event):
        if event.type == pygame.MOUSEMOTION:
            self.hover = self.button_rect.collidepoint(event.pos)

        elif event.type == pygame.MOUSEBUTTONDOWN:
            if self.button_rect.collidepoint(event.pos):
                from game.state import GameState
                from scenes.forest import ForestScene
                state = GameState()
                self.manager.push(ForestScene(self.manager, state, self.audio))



    def update(self, dt):
        pass
    
    def on_enter(self):
         """Llamado automáticamente cuando la escena se apila."""
    pass

    def on_exit(self):
        """Llamado al salir de la escena."""
    pass

    def draw(self):
        self.screen.blit(self.bg, (0, 0))
        self.screen.blit(self.title_surf, self.title_rect)

        # Botón dinámico
        color = PALETTE["accent2"] if self.hover else PALETTE["accent"]
        pygame.draw.rect(self.screen, color, self.button_rect, border_radius=20)
        pygame.draw.rect(self.screen, PALETTE["shadow"], self.button_rect, 2, border_radius=20)
        text_rect = self.button_text.get_rect(center=self.button_rect.center)
        self.screen.blit(self.button_text, text_rect)

        # Pie
        foot = self.font_sub.render("Una pequeña aventura", True, PALETTE["ink"])
        self.screen.blit(foot, (WIDTH//2 - foot.get_width()//2, HEIGHT - 60))
