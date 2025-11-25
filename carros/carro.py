#creando la clase
class carro:
  #creando atributos constructor
  def __init__(self,modelo,color,motor,numero_de_puertas,capacidad_de_pasajeros,tipo_de_combustible):
    self.modelo = modelo
    self.color = color
    self.motor = motor
    self.numero_de_puertas = numero_de_puertas
    self.capacidad_de_pasajeros = capacidad_de_pasajeros
    self.tipo_de_combustible = tipo_de_combustible

 #creando funciones
  def arranque(self):
    print(f"el carro arranco")

  def apagado(self):
    print(f"el carro apagado")

  def aceleracion_frenado(self):
    print(f"el carro arranca y frena")

  def sistema_de_direccion(self):
    print(f"el carro tiene direccion")

  def climatizacion(self):
    print(f"el carro tiene aire acondicionado")

  def tipo_de_seguridad(self):
    print(f"el carro tiene una alarma")

  def luces (self):
    print(f"el carro tiene luces que alumbran XD")

  def sistema_de_ventana(self):
    print(f"el carro tiene ventanas")

  def sistema_de_espejo(self):
    print(f"el carro tiene un espejo")

  def __str__(self):
    return f"modelo: {self.modelo} color: {self.color} motor: {self.motor} numeros de puertas {self.numeros_de_puertas} capacidad_de_pasajeros {self.capacidad_de_pasajeros} tipo de combustible {self.tipo_de_combustible}"

