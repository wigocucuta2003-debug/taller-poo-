class animal:
    def __init__(self, nombre, edad, habitad, dieta, tamaño, color):
        self.nombre = nombre
        self.edad = edad
        self.habitad = habitad #atribitos de la clase animales 
        self.dieta = dieta
        self.tamaño = tamaño
        self.color = color

    #metodos de instancia de la clase 
    def moverse (self):
        print(f"el animal se esta moviendo")

    def comunicacion (self):
        print(f"el animal se esta comunicando")

    def reproduccion (self):
        print(f"el animal esta cogiendo")

    def adaptacion (self):
        print(f"se abapta al entorno")

    def instinto (self):
        print(f"instinto animal activado")

    def descanso (self):
        print(f"el animal esta durmiendo")

    def sueño (self):
        print(f"¿los animales sueñan?")

    def interacion_social (self):
        print(f"el animal esta en manada")
