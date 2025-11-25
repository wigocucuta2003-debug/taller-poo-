from animales import animal
class cuervo(animal):
    def __init__(self, nombre, edad, habitad, dieta, tamaño, color, carroñero):
        super(self, nombre, edad, habitad, dieta, tamaño, color)
        self.carroñero = carroñero