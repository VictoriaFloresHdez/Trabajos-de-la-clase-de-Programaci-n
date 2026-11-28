gastos = []

def agregar_gasto():
    descripcion = input("Describe tu gasto: ")

    while True:
        try:
            monto = float(input("Monto ($): "))
            if monto <= 0:
                print("El monto debe ser mayor a 0")
            else:
                break
        except ValueError:
            print("Escribe un número, no letras")

    categoria = input("Categoría (Comida/Transporte/Ocio/Otros): ")

    gasto = {"descripcion": descripcion, "monto": monto, "categoria": categoria}
    gastos.append(gasto)
    print("-> Gasto registrado con éxito.")


def mostrar_gastos():
    if len(gastos) == 0:
        print("No hay gastos registrados.")
    else:
        numero = 1
        for gasto in gastos:
            print(numero, ".", gasto["descripcion"], "- $", gasto["monto"], "-", gasto["categoria"])
            numero = numero + 1


def filtrar_categoria():
    categoria = input("¿Qué categoría quieres ver? ")
    encontrado = False

    for gasto in gastos:
        if gasto["categoria"].lower() == categoria.lower():
            print(gasto["descripcion"], "- $", gasto["monto"])
            encontrado = True

    if encontrado == False:
        print("No hay gastos en esa categoría.")


def calcular_resumen():
    total = 0
    categorias = {}

    for gasto in gastos:
        total = total + gasto["monto"]
        cat = gasto["categoria"]

        if cat in categorias:
            categorias[cat] = categorias[cat] + gasto["monto"]
        else:
            categorias[cat] = gasto["monto"]

    print("--- RESUMEN DE GASTOS ---")
    print("Total general: $", total)
    for cat in categorias:
        print("*", cat, ": $", categorias[cat])


# Programa principal
opcion = 0

while opcion != 5:
    print("")
    print("=== GESTOR DE GASTOS ===")
    print("1. Registrar gasto")
    print("2. Ver todos los gastos")
    print("3. Filtrar por categoría")
    print("4. Ver resumen total")
    print("5. Salir")

    try:
        opcion = int(input("Elige una opción: "))
    except ValueError:
        print("Escribe un número del 1 al 5")
        opcion = 0
        continue

    if opcion == 1:
        agregar_gasto()
    elif opcion == 2:
        mostrar_gastos()
    elif opcion == 3:
        filtrar_categoria()
    elif opcion == 4:
        calcular_resumen()
    elif opcion == 5:
        print("¡Hasta luego!")
    else:
        print("Opción no válida")