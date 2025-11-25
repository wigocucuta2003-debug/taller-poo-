from carro  import carro
from clase_hija_ford import Carro_ford
from clase_hija_mazda import Carro_mazda
from clase_hija_nissan import Carro_nissan
from base_de_datos import base_datos

#...........................................codigo principal............................


# se llama el metodo del objeto
carro_ford = carro("ford", "gris", "v8", "dos puertas", "cuatro pasajeros", "gasolina")
carro_nissan = carro("nissan", "azul", "RB26", "cuatro puertas", "cuatro pasajeros", "gasolina")
carro_mazda = carro("mazda", "blanco", "motor rotativo", "dos puestas", "dos pasajeros", "gasolina")
base_datos = base_datos()


#....................................menu............................................



while True:
    print("""1. carro ford 
2. carro mazda 
3.carro nissan""")
    opcion_carro= int(input("que auto desea usar?"))
    match opcion_carro:
        case 1:
            carro_ford = carro("ford", "gris", "v8", "dos puertas", "cuatro pasajeros", "gasolina")
            print("ford mustang")
            base_datos.guardar_inf(carro_ford)
            base_datos.imprimir_lista(1)

        case 2:
            carro_mazda = carro("mazda", "blanco", "motor rotativo", "dos puestas", "dos pasajeros", "gasolina")
            print("mazda 350Z")
            base_datos.guardar_inf(carro_mazda)
            base_datos.imprimir_lista(2)

        case 3:
            carro_nissan = carro("nissan", "azul", "RB26", "cuatro puertas", "cuatro pasajeros", "gasolina")
            print("nissan skarline gtr r34")
            base_datos.guardar_inf(carro_nissan)
            base_datos.imprimir_lista(3)

guardar_inf()
imprimir_lista()

