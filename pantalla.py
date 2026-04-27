import pygame

class Pantalla:
    def __init__(self):
        pygame.init()
        
        self.superficie = pygame.display.set_mode((800,400))
        pygame.display.set_caption("Charlie's Dino Run")
        
        self.reloj = pygame.time.Clock()
        self.corriendo = True
        
    def limpiar(self):
        self.superficie.fill((240,240,240))
        
    def actualizar(self):
        pygame.display.flip()
        self.reloj.tick(60)
        
    def cerrar(self):
        self.corriendo = False
