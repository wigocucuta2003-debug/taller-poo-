class base_datos:
    def __init__(self):
        self.lista_de_animales = []

    def guardar_inf(self, obj_guardar):
        self.lista_de_animales.append(obj_guardar)

    def imprimir_lista (self, opcion):
        self.opcion = opcion
        for nuevo_obj in self.lista_de_animales:

            match opcion:
                case 1:
                    print(f"nombre:  {nuevo_obj.nombre}")
                    print(f"edad {nuevo_obj.edad}")
                    print(f"habitad {nuevo_obj.habitad}")
                    print(f"dieta {nuevo_obj.dieta}")
                    print(f"tamaño {nuevo_obj.tamaño}")
                    print(f"color {nuevo_obj.color}")
                    nuevo_obj.moverse()
                    nuevo_obj.comunicacion()
                    nuevo_obj.reproduccion()
                    nuevo_obj.adaptacion()
                    nuevo_obj.instinto()
                    nuevo_obj.descanso()
                    nuevo_obj.sueño() 
                    nuevo_obj.interaccion_social()
                    nuevo_obj.avilidad_caza()

                case 2:
                    print(f"nombre:  {nuevo_obj.nombre}")
                    print(f"edad {nuevo_obj.edad}")
                    print(f"habitad {nuevo_obj.habitad}")
                    print(f"dieta {nuevo_obj.dieta}")
                    print(f"tamaño {nuevo_obj.tamaño}")
                    print(f"color {nuevo_obj.color}")
                    nuevo_obj.moverse()
                    nuevo_obj.comunicacion()
                    nuevo_obj.reproduccion()
                    nuevo_obj.adaptacion()
                    nuevo_obj.instinto()
                    nuevo_obj.descanso()
                    nuevo_obj.sueño() 
                    nuevo_obj.interaccion_social()
                    nuevo_obj.sabueso()
                    nuevo_obj.rastreador()

                case 3:
                    print(f"nombre:  {nuevo_obj.nombre}")
                    print(f"edad {nuevo_obj.edad}")
                    print(f"habitad {nuevo_obj.habitad}")
                    print(f"dieta {nuevo_obj.dieta}")
                    print(f"tamaño {nuevo_obj.tamaño}")
                    print(f"color {nuevo_obj.color}")
                    nuevo_obj.moverse()
                    nuevo_obj.comunicacion()
                    nuevo_obj.reproduccion()
                    nuevo_obj.adaptacion()
                    nuevo_obj.instinto()
                    nuevo_obj.descanso()
                    nuevo_obj.sueño() 
                    nuevo_obj.interaccion_social()
                    nuevo_obj.carroñero()
                    