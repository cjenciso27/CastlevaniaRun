import pygame

class Enemigo:
    def __init__(self, x, y, ancho, alto, animacion, velocidad):
        self.rect = pygame.Rect(x, y, ancho, alto)
        self.animacion = animacion
        self.velocidad = velocidad
        self.imagen = self.animacion.frames[0]
        
    def actualizar(self):
        # Movimiento (solo avanza a la izquierda)
        self.rect.x -= self.velocidad
            
        # Animación
        self.imagen = self.animacion.obtener_imagen_actual()