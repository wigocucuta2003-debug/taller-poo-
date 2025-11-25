from botella import botella
from clase_botella_hija_plastica import botella_plastica
from clase_botella_hija_vidrio import botella_vidrio
from clase_botella_hija_aliminio import botella_aluminio

 
#..............................codigo principal..................................


#se llama el metodo del objeto
botella_plastica = botella("plastico", "150lt", "oblicual", "original", "redonda", "artisticos")
botella_vidrio = botella("vidrio", "200lt", "cilindrico ovalada", "unico", "redondo", "detallados")
botella_aluminio = botella("aluminio", "100lt", "colindrica", "exclusivo", "chapa", "grafico")

#......................................menu..........................................

while True:
    print("""1.botella plastica
2.botella vidrio
3. botella aluminio""")
    opcion_carro = int(input("¿que botella desea usar?"))
    match opcion_carro:

        case 1:
            botella_plastica = botella("plastico", "150lt", "oblicual", "original", "redonda", "artisticos")
            print("botella plastica")
            base_dato.guardar_inf("botella plastica")
            base_datos.imprimir_lista(1)

        case 2:
            botella("vidrio", "200lt", "cilindrico ovalada", "unico", "redondo", "detallados")
            print("botella vidrio")
            base_dato.guardar_inf("botella vidrio")
            base_datos.imprimir_lista(2)
            
        case 3:
            botella("aluminio", "100lt", "colindrica", "exclusivo", "chapa", "grafico")
            print("botella")
            base_dato.guardar_inf("botella aliminio")
            base_datos.imprimir_lista(3)

guardar_inf()
imprimir_lista()

