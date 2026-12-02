def calcular_promedio(n1, n2, n3, n4, n5):
    promedio = (n1 + n2 + n3 + n4 + n5) / 5
    return promedio

def analizar_promedio(promedio):
    if promedio >= 7:
        return "Aprobado"
    else:
        return "Desaprobado"

nota1 = float(input("Ingrese la nota 1: "))
nota2 = float(input("Ingrese la nota 2: "))
nota3 = float(input("Ingrese la nota 3: "))
nota4 = float(input("Ingrese la nota 4: "))
nota5 = float(input("Ingrese la nota 5: "))

promedio = calcular_promedio(nota1, nota2, nota3, nota4, nota5)

print("Promedio:", promedio)
print(analizar_promedio(promedio))
