from enemigo import Enemigo
from animacion import Animacion

class Murcielago(Enemigo):
    def __init__(self):
        animacion_bat = Animacion("Sprites/Enemigos", "bat", 3, 5)
        # Cambio: X inicia en 805 (los demás valores quedan igual)
        super().__init__(805, 305, 16, 24, animacion_bat, 8)