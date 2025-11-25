class base_datos:

    def __init__(self):
        self.lista_de_botellas = []

    def guardar_inf(self, obj_guardar):
        self.lista_de_botellas.append(obj_guardar)

    def imprimir_lista (self, opcion):
        self.opcion = opcion
        for nuevo_obj in self.lista_de_botellas:
            
            match opcion: 
                case 1:
                    print(f"material:  {nuevo_obj.material}")
                    print(f"capacidad:  {nuevo_obj.capacidad}")
                    print(f"forma:  {nuevo_obj.forma}")
                    print(f"diseño:  {nuevo_obj.diseño}")
                    print(f"tapa:  {nuevo_obj.tapa}")
                    print(f"grabados:  {nuevo_obj.grabados}")
                    nuevo_obj.asignacion_de_material()
                    nuevo_obj.reutilizable()
                    nuevo_obj.flexible()
                    print("\n")
