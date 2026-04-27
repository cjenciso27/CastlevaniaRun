import pygame
import random
import sys
import os
from pantalla import Pantalla
from graficos import Graficos
from dino import Dino
from esqueleto import Esqueleto
from murcielago import Murcielago
from capa_parallax import CapaParallax
from sonido import Sonido

TOP_SCORE = 0

def resource_path(relative_path):
    try:
        base_path = sys._MEIPASS
    except Exception:
        base_path = os.path.abspath(".")
    return os.path.join(base_path, relative_path)

def main():
    global TOP_SCORE
    mi_pantalla = Pantalla()
    mi_sonido = Sonido()
    mi_sonido.reproducir_musica()
    
    juego_terminado = False
    mi_dino = Dino()
    lista_enemigos = []
    score = 0
    velocidad_juego = 4
    contador_frames = 0
    ultimo_aumento_score = 0
    
    # Nota: Aquí pasamos las rutas normales, la conversión se hará dentro de CapaParallax
    mi_fondo = CapaParallax("Sprites/Fondo/fondo.png", 1, 800, 400)
    mi_suelo = CapaParallax("Sprites/Fondo/suelo.png", velocidad_juego, 800, 400)
    
    mis_graficos = Graficos(mi_pantalla, mi_dino, lista_enemigos, mi_fondo, mi_suelo)
    
    EVENTO_NUEVO_ENEMIGO = pygame.USEREVENT + 1
    pygame.time.set_timer(EVENTO_NUEVO_ENEMIGO, 1000)
    
    clock = pygame.time.Clock()
    
    while mi_pantalla.corriendo:
        for evento in pygame.event.get():
            if evento.type == pygame.QUIT:
                mi_pantalla.cerrar()
            
            if not juego_terminado:
                if evento.type == EVENTO_NUEVO_ENEMIGO:
                    # (Lógica de generación de enemigos igual...)
                    if len(lista_enemigos) == 0 or lista_enemigos[-1].rect.x <= 600:
                        ClaseEnemigo = random.choice([Esqueleto, Murcielago])
                        nuevo = ClaseEnemigo()
                        nuevo.velocidad = velocidad_juego + 2 
                        lista_enemigos.append(nuevo)
                    
                    t_random = random.randint(500, 2000)
                    pygame.time.set_timer(EVENTO_NUEVO_ENEMIGO, t_random)

                if evento.type == pygame.KEYDOWN:
                    if evento.key in [pygame.K_SPACE, pygame.K_UP]:
                        # --- SONIDO DE SALTO ---
                        # Solo suena si Simón realmente va a saltar (no está en el aire ni agachado)
                        if not mi_dino.esta_saltando and not mi_dino.esta_agachado:
                            mi_sonido.reproducir_salto()
                        mi_dino.saltar()
                        
                    if evento.key == pygame.K_DOWN:
                        mi_dino.agacharse()
                        
                if evento.type == pygame.KEYUP and evento.key == pygame.K_DOWN:
                    mi_dino.levantarse()
            else:
                if evento.type == pygame.KEYDOWN and evento.key == pygame.K_RETURN:
                    # Al reiniciar, la música volverá a empezar automáticamente
                    main() 
                    return

        if not juego_terminado:
            mi_dino.actualizar()
            mi_fondo.actualizar()
            mi_suelo.actualizar()
            
            # (Lógica de score igual...)
            contador_frames += 1
            if contador_frames >= 30:
                score += 1
                contador_frames = 0
                if score % 50 == 0 and score != ultimo_aumento_score:
                    velocidad_juego += 1
                    mi_suelo.velocidad = velocidad_juego
                    for e in lista_enemigos: e.velocidad = velocidad_juego + 2
                    ultimo_aumento_score = score
            
            for enemigo in lista_enemigos[:]:
                enemigo.actualizar()
                if mi_dino.rect.colliderect(enemigo.rect):
                    # --- ¡MUERTE! ---
                    juego_terminado = True
                    mi_sonido.detener_musica()      # Paramos la música
                    mi_sonido.reproducir_explosion() # ¡BOOM!
                    mi_dino.morir()
                    if score > TOP_SCORE: TOP_SCORE = score
                
                if enemigo.rect.x < -50:
                    lista_enemigos.remove(enemigo)
        else:
            mi_dino.actualizar()

        mi_pantalla.limpiar()
        mis_graficos.dibujar_todo(score, TOP_SCORE, juego_terminado)
        mi_pantalla.actualizar()
        clock.tick(60)
            
    pygame.quit()

if __name__ == "__main__":
    main()