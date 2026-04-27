import pygame

class Graficos:
    def __init__(self, pantalla, dino, enemigos, fondo, suelo):
        self.pantalla = pantalla
        self.dino = dino
        self.enemigos = enemigos
        self.fondo = fondo
        self.suelo = suelo
        pygame.font.init()
        self.fuente = pygame.font.SysFont("Arial", 25)

    def dibujar_todo(self, score, top_score, juego_terminado):
        # Dibujado de fondo y suelo
        self.pantalla.superficie.blit(self.fondo.imagen, (self.fondo.x1, 0))
        self.pantalla.superficie.blit(self.fondo.imagen, (self.fondo.x2, 0))
        self.pantalla.superficie.blit(self.suelo.imagen, (self.suelo.x1, 0))
        self.pantalla.superficie.blit(self.suelo.imagen, (self.suelo.x2, 0))
        
        for enemigo in self.enemigos:
            self.pantalla.superficie.blit(enemigo.imagen, (enemigo.rect.x, enemigo.rect.y))
        
        self.pantalla.superficie.blit(self.dino.imagen, (self.dino.rect.x, self.dino.rect.y))

        # UI
        txt_score = self.fuente.render(f"Score: {score}", True, (255, 255, 255))
        txt_top = self.fuente.render(f"HI: {top_score}", True, (200, 200, 200))
        self.pantalla.superficie.blit(txt_score, (10, 10))
        self.pantalla.superficie.blit(txt_top, (10, 40))
        
        # --- MOSTRAR HITBOXES (Debug) ---
        
        # 1. Dibujar el rectángulo de Simón (en rojo)
        # El '2' al final es el grosor de la línea
        # pygame.draw.rect(self.pantalla.superficie, (255, 0, 0), self.dino.rect, 2)
        
        # 2. Dibujar el rectángulo de cada enemigo (en verde)
        # for enemigo in self.enemigos:
            # pygame.draw.rect(self.pantalla.superficie, (0, 255, 0), enemigo.rect, 2)

        if juego_terminado:
            overlay = pygame.Surface((800, 400), pygame.SRCALPHA)
            overlay.fill((0, 0, 0, 150))
            self.pantalla.superficie.blit(overlay, (0,0))
            txt_game_over = self.fuente.render("GAME OVER", True, (255, 50, 50))
            txt_reiniciar = self.fuente.render("ENTER para reiniciar", True, (255, 255, 255))
            self.pantalla.superficie.blit(txt_game_over, (330, 150))
            self.pantalla.superficie.blit(txt_reiniciar, (300, 200))