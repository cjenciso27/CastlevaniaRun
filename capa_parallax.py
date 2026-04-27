import pygame
import sys
import os

def resource_path(relative_path):
    try:
        base_path = sys._MEIPASS
    except Exception:
        base_path = os.path.abspath(".")
    return os.path.join(base_path, relative_path)

class CapaParallax:
    def __init__(self, ruta_imagen, velocidad, ancho_pantalla, alto_pantalla):
        self.velocidad = velocidad
        self.ancho = ancho_pantalla
        
        # ✅ Aplicamos resource_path a la imagen de fondo/suelo
        imagen_original = pygame.image.load(resource_path(ruta_imagen)).convert_alpha()
        self.imagen = pygame.transform.scale(imagen_original, (ancho_pantalla, alto_pantalla))
        
        self.x1 = 0
        self.x2 = self.ancho

    def actualizar(self):
        self.x1 -= self.velocidad
        self.x2 -= self.velocidad

        if self.x1 <= -self.ancho:
            self.x1 = self.x2 + self.ancho

        if self.x2 <= -self.ancho:
            self.x2 = self.x1 + self.ancho