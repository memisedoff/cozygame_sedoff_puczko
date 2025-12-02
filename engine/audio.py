import pygame

class AudioManager:
    def __init__(self):
        if not pygame.mixer.get_init():
            pygame.mixer.init()

    def play_music(self, path, volume=0.5, loop=True):
        try:
            pygame.mixer.music.load(path)
            pygame.mixer.music.set_volume(volume)
            pygame.mixer.music.play(-1 if loop else 0)
        except Exception as e:
            print(f"[AudioManager] No se pudo reproducir música: {e}")

    def stop_music(self):
        pygame.mixer.music.stop()

    def play_sound(self, path, volume=0.5):
        try:
            sound = pygame.mixer.Sound(path)
            sound.set_volume(volume)
            sound.play()
        except Exception as e:
            print(f"[AudioManager] No se pudo reproducir efecto: {e}")

class Audio:
    def __init__(self):
        self.sfx_click = pygame.mixer.Sound("assets/audio/ui_click.wav")
        self.ambience = pygame.mixer.Sound("assets/audio/ambience_loop.wav")
        self.ambience.set_volume(0.15)

    def play_click(self):
        self.sfx_click.play()

    def play_ambience(self):
        # reproducir en loop
        self.ambience.play(loops=-1)

    def stop_ambience(self):
        self.ambience.stop()