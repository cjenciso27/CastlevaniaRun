import pygame
import sys
import os

def resource_path(relative_path):
    try:
        base_path = sys._MEIPASS
    except Exception:
        base_path = os.path.abspath(".")
    return os.path.join(base_path, relative_path)

class Sonido:
    def __init__(self):
        pygame.mixer.init()
        # ✅ Envolvemos cada ruta de sonido
        self.sonido_salto = pygame.mixer.Sound(resource_path("Sonidos/jump.wav"))
        self.sonido_explosion = pygame.mixer.Sound(resource_path("Sonidos/explosion_low.wav"))
        self.musica_fondo = resource_path("Sonidos/Square Hammer [8 Bit Tribute to Ghost] - 8 Bit Universe.mp3")
        
        self.musica_fondo = resource_path("Sonidos/Square Hammer [8 Bit Tribute to Ghost] - 8 Bit Universe.mp3")

    def reproducir_musica(self):
        try:
            pygame.mixer.music.load(self.musica_fondo)
            pygame.mixer.music.set_volume(0.4)
            pygame.mixer.music.play(-1)
        except pygame.error as e:
            print(f"Error: {e}")
            
    def reproducir_salto(self):
        self.sonido_salto.play()

    def reproducir_explosion(self):
        self.sonido_explosion.play()

    def detener_musica(self):
        pygame.mixer.music.stop()