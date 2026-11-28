longitudes = {1: 1}
numero_mayor = 0
cadena_mayor = 0

for inicio in range(1, 1000000):

    n = inicio
    secuencia = []

    while n not in longitudes:
        secuencia.append(n)

        if n % 2 == 0:
            n = n // 2
        else:
            n = 3 * n + 1

    longitud = longitudes[n]

    for numero in reversed(secuencia):
        longitud += 1
        longitudes[numero] = longitud
    if longitud > cadena_mayor:
        cadena_mayor = longitud
        numero_mayor = inicio

print("RESULTADOS DE LA SECUENCIA DE COLLATZ")
print("Número inicial:", numero_mayor)
print("Cantidad de términos:", cadena_mayor)