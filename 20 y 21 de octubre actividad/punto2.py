estudiantes_asistentes=[]

while True:
    nombre= input("ingrese su nombre: ")
    if nombre == "fin":
        break
    estudiantes_asistentes.append(nombre)

    print(f"el total de asistentes", len(estudiantes_asistentes))
    print("lista de estudiantes:")

    for nombre in estudiantes_asistentes:
        print(f"esta presente",nombre)



