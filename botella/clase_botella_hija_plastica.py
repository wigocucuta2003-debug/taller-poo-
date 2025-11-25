#creando la clase hija
class botella_plastica:
    def __init__(self, material, capacidad, forma, diseño, tapa, grabados, reutilizable, flexible):
        super().__init__(material, capacidad, forma, diseño, tapa, grabados)#esto es lo que tienen en comun padre hija
        self.reutilizable = reutilizable #esto es propio de la hija
        self.flexible = flexible
               


      