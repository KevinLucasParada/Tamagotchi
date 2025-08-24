class Tamagotchi:
    def __init__(self, nombre, color, salud=50, felicidad=50, energia=50):
        self.nombre = nombre
        self.color = color
        self.salud = salud
        self.felicidad = felicidad
        self.energia = energia

    def jugar(self):
        self.felicidad += 10
        self.salud -= 5

    def comer(self):
        self.felicidad += 5
        self.salud += 10

    def curar(self):
        self.salud += 20
        self.felicidad -= 5
