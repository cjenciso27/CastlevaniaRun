from enemigo import Enemigo
from animacion import Animacion

class Esqueleto(Enemigo):
    def __init__(self):
        animacion_esq = Animacion("Sprites/Enemigos", "caminar", 2, 8)
        # Cambio: X inicia en 805 (los demás valores quedan igual)
        super().__init__(805, 324, 25, 46, animacion_esq, 8)