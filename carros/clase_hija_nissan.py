from carro import carro
#clase de la hija
class Carro_nissan (carro):
    def __init__(self,modelo,color,motor,numero_de_puertas,capacidad_de_pasajeros,tipo_de_combustible,amortiguadores,diferencial_cerrado):
        super().__init__(modelo,color,motor,numero_de_puertas,capacidad_de_pasajeros,tipo_de_combustible)
        self.amortiguadores = amortiguadores
        self.diferencial_cerrado = diferencial_cerrado
  