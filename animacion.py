import pygame
import sys
import os

def resource_path(relative_path):
    try:
        base_path = sys._MEIPASS
    except Exception:
        base_path = os.path.abspath(".")
    return os.path.join(base_path, relative_path)

class Animacion:
    def __init__(self, ruta, prefijo, cantidad_frames, velocidad):
        self.frames = []
        self.velocidad = velocidad
        self.frame_actual = 0
        self.contador_tiempo = 0
        
        for i in range(1, cantidad_frames + 1):
            ruta_imagen = f"{ruta}/{prefijo}_{i}.png"
            # ✅ Aquí es donde ocurre la magia para el .exe
            imagen = pygame.image.load(resource_path(ruta_imagen)).convert_alpha()
            self.frames.append(imagen)
                       
    def obtener_imagen_actual(self):
        self.contador_tiempo += 1
        
        if self.contador_tiempo >= self.velocidad:
            self.contador_tiempo = 0
            self.frame_actual += 1
            
            if self.frame_actual >= len(self.frames):
                self.frame_actual = 0
                
        return self.frames[self.frame_actual]
    
    def reiniciar(self):
        self.frame_actual = 0
        self.contador_tiempo = 0