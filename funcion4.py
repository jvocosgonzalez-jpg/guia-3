def calcular_turno(precio_base,es_socio,luz):
    precio_final = precio_base
    if es_socio:
        descuento = precio_base * 0.10
        precio_final -= descuento

    if luz:
        precio_final += 2000
    return (precio_final)

precio = int(input("inngrese el valor del turno") )
socio = input("¿sos socio?")
if socio == "si":
    socio = True
else:
    socio= False

luz = input("¿las luces estaban prendidas?")
if luz  == "si":
    luz = True
else:
    luz = False

final= calcular_turno(precio,socio,luz)
print("precio final : $",final )





    

