from animales import animal

class gato (animal):
    def __init__ (self, nombre, edad, habitad, dieta, tamaño, color, avilidad_caza):
        super().__init__(self, nombre, edad, habitad, dieta, tamaño, color)
        self.avilidad_caza = avilidad_caza

