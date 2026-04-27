import pygame
from animacion import Animacion

import sys
import os

TOP_SCORE = 0


class Dino:
    def __init__(self):
        self.rect = pygame.Rect(50, 323, 29, 47)
        self.velocidad_y = 0
        self.gravedad = 0.8
        self.fuerza_salto = -12
        self.esta_saltando = False
        self.esta_agachado = False
        self.esta_vivo = True 
        
        self.anim_caminar = Animacion("Sprites/Simon", "caminar", 6, 5)
        self.anim_agacharse = Animacion("Sprites/Simon", "agacharse", 6, 5)
        self.anim_saltar = Animacion("Sprites/Simon", "saltar", 1, 100)
        self.anim_explosion = Animacion("Sprites/Simon", "explosion", 6, 5)
        self.imagen = self.anim_caminar.frames[0]

    def morir(self):
        self.esta_vivo = False
        self.anim_explosion.reiniciar()

    def saltar(self):
        if not self.esta_saltando and not self.esta_agachado:
            self.velocidad_y = self.fuerza_salto
            self.esta_saltando = True

    def agacharse(self):
        if not self.esta_saltando:
            self.esta_agachado = True
            self.rect.height = 36
            self.rect.width = 25
            self.rect.bottom = 370

    def levantarse(self):
        self.esta_agachado = False
        self.rect.height = 47
        self.rect.width = 29
        self.rect.bottom = 370

    def actualizar(self):
        if not self.esta_vivo:
            self.imagen = self.anim_explosion.obtener_imagen_actual()
            return
        
        self.velocidad_y += self.gravedad
        self.rect.y += self.velocidad_y
        if self.rect.bottom >= 370:
            self.rect.bottom = 370
            self.velocidad_y = 0
            self.esta_saltando = False
            
        if self.esta_saltando:
            self.imagen = self.anim_saltar.obtener_imagen_actual()
        elif self.esta_agachado:
            self.imagen = self.anim_agacharse.obtener_imagen_actual()
        else:
            self.imagen = self.anim_caminar.obtener_imagen_actual()