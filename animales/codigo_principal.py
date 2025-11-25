from animales import animal
from clase_gato_hija import gato 
from clase_perro_hija import perro
from clase_cuervo_hija import cuervo
from base_de_datos import base_datos

#..................................codigo principal...................................
#se crea la instancia de objeto
gato = animal("mincho", "3", "calle", "ratones", "46cm", "blanco con negro")
perro = animal("taizon", "7", "campo", "carnivoro", "64cm", "cafe")
cuervo = animal("nunca-mas", "9", "el bosque", "animales muertos", "17cm", "negro")


#...................................menu.............................................

while True:
    print("1.gato \n 2.perro \n 3.cuervo")
    opcion_carro= int(input("que auto desea usar?"))

    match opcion_carro:
        case 1:
            animal_gato = animal("mincho", "3", "calle", "ratones", "46cm", "blanco con negro")
            print("gato")
            base_datos.guardar_inf(gato)
            base_datos.imprimir_lista(1)

        case 2:
            animal_perro = animal("taizon", "7", "campo", "carnivoro", "64cm", "cafe")
            print("gato")
            base_datos.guardar_inf(perro)
            base_datos.imprimir_lista(2)

        case 3:
            animal_cuervo = animal("nunca-mas", "9", "el bosque", "animales muertos", "17cm", "negro")
            print("cuervo")
            base_datos.guardar_inf(cuervo)
            base_datos.imprimir_lista(3)

    
