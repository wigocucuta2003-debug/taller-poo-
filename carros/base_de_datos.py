
class base_datos:

    def __init__(self):
        self.lista_de_carro = []

    def guardar_inf(self, obj_guardar):
        self.lista_de_carro.append(obj_guardar)

    def imprimir_lista (self, opcion):
        self.opcion = opcion
        for nuevo_obj in self.lista_de_carro:
            
            match opcion: 
                case 1:
                    print(f"modelo:  {nuevo_obj.modelo}")
                    print(f"color:  {nuevo_obj.color}")
                    print(f"motor:  {nuevo_obj.motor}")
                    print(f"numeros de ouetrtas:  {nuevo_obj.numero_de_puertas}")
                    print(f"capacidad de pasajeros:  {nuevo_obj.capacidad_de_pasajeros}")
                    print(f"tipo de combustible:  {nuevo_obj.tipo_de_combustible}")
                    print(f"tipo de seguridad:  {nuevo_obj.tipo_de_seguridad}")
                    print(f"sistemas antinieblas:  {nuevo_obj.sistema_antinieblas}")
                    print(f"sistema de direccion:  {nuevo_obj.sistema_de_direccion}")
                    nuevo_obj.arrancar()
                    nuevo_obj.apagar()
                    nuevo_obj.aceleracion_frenado()
                    nuevo_obj.sistema_de_direccion()
                    nuevo_obj.climatizacion()
                    nuevo_obj.verificar_tipo_de_seguridad()
                    nuevo_obj.luces()
                    nuevo_obj.sistema_de_ventana()
                    nuevo_obj.sistema_de_espejo()
                    print("\n")


                case 2:
                    print(f"modelo:  {nuevo_obj.modelo}")
                    print(f"color:  {nuevo_obj.color}")
                    print(f"motor:  {nuevo_obj.motor}")
                    print(f"numero de puestas:  {nuevo_obj.numero_de_puertas}")
                    print(f"capacidad de pasajeros:  {nuevo_obj.capacidad_de_pasajeros}")
                    print(f"tipo de combustible:  {nuevo_obj.tipo_de_combustible}")
                    print(f"parabrisas:  {nuevo_obj.parabrisas}")
                    print(f"barras:  {nuevo_obj.barras}")
                    nuevo_obj.arrancar()
                    nuevo_obj.apagar()
                    nuevo_obj.aceleracion_frenado()
                    nuevo_obj.sistema_de_direccion()
                    nuevo_obj.climatizacion()
                    nuevo_obj.verificar_tipo_de_seguridad()
                    nuevo_obj.luces()
                    nuevo_obj.sistema_de_ventana()
                    nuevo_obj.sistema_de_espejo()
                    print("\n")


                case 3:
                    print(f"modelo:  {nuevo_obj.modelo}")
                    print(f"color:  {nuevo_obj.color}")
                    print(f"motor:  {nuevo_obj.motor}")
                    print(f"numero de puestas:  {nuevo_obj.numero_de_puertas}")
                    print(f"capacidad de pasajeros:  {nuevo_obj.capacidad_de_pasajeros}")
                    print(f"tipo de combustible:  {nuevo_obj.tipo_de_combustible}")
                    print(f"amortiguadores:  {nuevo_obj.amortiguadores}")
                    print(f"diferencial cerrado:  {nuevo_obj.diferencial_cerrado}")
                    nuevo_obj.arrancar()
                    nuevo_obj.apagar()
                    nuevo_obj.aceleracion_frenado()
                    nuevo_obj.sistema_de_direccion()
                    nuevo_obj.climatizacion()
                    nuevo_obj.verificar_tipo_de_seguridad()
                    nuevo_obj.luces()
                    nuevo_obj.sistema_de_ventana()
                    nuevo_obj.sistema_de_espejo()
                    print("\n")

        