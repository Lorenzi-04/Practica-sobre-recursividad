def suma_digitos_recursiva(n):
    
    # Caso base: numero de un solo digito
    if n < 10:
        return n

    #Caso recursivo: ultimo digito + suma del resto
    ultimo_digito = n % 10
    resto_numero = n // 10

    return ultimo_digito + suma_digitos_recursiva(resto_numero)


numero = 12345
resultado = suma_digitos_recursiva(numero)
print(f"La suma de los dígitos de {numero} es: {resultado}")


def suma_digitos_iterativa(n):

    suma = 0

    while n > 0:
        # Extraer el último dígito y sumarlo
        ultimo_digito = n % 10
        suma += ultimo_digito

        # Eliminar el último dígito procesado
        n = n // 10

    return suma
    
numero = 12345
resultado = suma_digitos_iterativa(numero)
print(f"Suma de dígitos de {numero} (iterativo): {resultado}")

