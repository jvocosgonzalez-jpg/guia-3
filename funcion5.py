def generar_tabla(num):
    for i in range(1,11):
        print(num*i)

numero = int(input("ingrese un numero"))
fin = generar_tabla(numero)
print(fin)