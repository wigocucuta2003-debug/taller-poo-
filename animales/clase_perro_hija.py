from animales import animal

class perro(animal):
    def __init__ (self, nombre, edad, habitad, dieta, tamaño, color, sabueso, rastreador):
        super().__init__(self, nombre, edad, habitad, dieta, tamaño, color)
        self.sabueso = sabueso
        self.rastreador = rastreador
        

