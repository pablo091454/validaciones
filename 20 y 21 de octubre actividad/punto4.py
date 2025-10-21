estudiantes = {}

while True:
    nombre = input("Ingresa el nombre del estudiante: ")
    if nombre == "fin":
        break

    notas = []
    while True:
        nota = input(f"Ingrese una nota para {nombre}: ")
        if  nota == "fin":
            break
        notas.append(float(nota))

    estudiantes[nombre] = notas

print("el promedios de cada estudiante es :")
for nombre, notas in estudiantes.items():
    promedio = sum(notas) / len(notas)
    print(f"{nombre}: {promedio}")

