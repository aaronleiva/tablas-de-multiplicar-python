limite_tablas = int(input("Ingrese la tablas: "))  #snake case
limiteMultiplicacion = int(input("Ingrese la multiplicacion: "))  #camel case
# variable controladora de tablas
tabla = 1
    # ciclo for para generar tablas de multiplicar
for tabla_begin in range(tabla, limite_tablas + 1):
    print("\n==============================")
    # print("\nTabla del #", tabla_begin)
    print(f"\nTabla del: {tabla_begin}")
    print("\n==============================")
        # ciclo  para generar multiplicaciones
    for multiplicacion in range(1, limiteMultiplicacion + 1):
        resultado = tabla_begin * multiplicacion
        print(tabla_begin, "*", multiplicacion, "=", resultado)

print("\nTablas generadas correctamente...")

# tablas usando do while

limite_tablas = int(input("Ingrese la tablas: "))
limite_multiplicacion = int(input("Ingrese la multiplicacion: "))
# variable controladora de tablas
tabla = 1
# CICLO WHILE genera tablas
while tabla < limite_tablas + 1:
    print("\n------------------------------")
    print("\nTabla del #", tabla)
    print("\n------------------------------")
    # Variable controladora de multiplicaciones
    multiplicacion = 1
    # ciclo para multiplicar
    while multiplicacion <= limite_multiplicacion:
            resultado = tabla * multiplicacion
            print(tabla, "*", multiplicacion, "=", resultado)
            multiplicacion += 1
    tabla += 1

print("\nTablas creadas correctamente.")


limite_tablas = int(input("Ingrese la tablas: "))
limite_multiplicacion = int(input("Ingrese la multiplicacion: "))
#variable controladora de tablas
tabla = 1
while tabla < limite_tablas + 1:
    print("\n------------------------------")
    print("\nTabla del #", tabla)
    print("\n------------------------------")
    multiplicacion = 1

    while multiplicacion <= limite_multiplicacion:
        resultado = tabla * multiplicacion
        print(tabla, "*", multiplicacion, "=", resultado)
        multiplicacion += 1
    tabla += 1


while True:
    print("\n------------------------------")
    print("\nTabla del #", tabla)
    print("\n------------------------------")
    multiplicacion = 1
    if multiplicacion > limite_multiplicacion:
        break
tabla+=1
print("\nTablas creadas correctamente.")