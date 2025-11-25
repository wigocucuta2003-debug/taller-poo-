from carro import carro
#clase de la hija
class Carro_mazda (carro):
    def __init__(self,modelo,color,motor,numero_de_puertas,capacidad_de_pasajeros,tipo_de_combustible,parabrisas,barras):
        super().__init__(modelo,color,motor,numero_de_puertas,capacidad_de_pasajeros,tipo_de_combustible)
        self.parabrisas = parabrisas
        self.barras = barras
        
        