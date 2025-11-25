from carro import carro
#clase de la hija
class Carro_ford (carro):
    def __init__(self,modelo,color,motor,numero_de_puertas,capacidad_de_pasajeros,tipo_de_combustible,tipo_de_seguridad,sistema_antiniebla,sistema_de_direccion):
        super().__init__(modelo,color,motor,numero_de_puertas,capacidad_de_pasajeros,tipo_de_combustible)
        self.tipo_de_seguridad = tipo_de_seguridad
        self.sistema_antiniebla = sistema_antiniebla
        self.sistema_de_direccion = sistema_de_direccion
  
  