def capital_acumulado_recursivo(capital_inicial, tasa_interes, años):

    # Caso base: después de 0 años, el capital es el inicial
    if años == 0:
        return capital_inicial
    
    # Caso recursivo: calcular el capital del año anterior y aplicar interés
    capital_año_anterior = capital_acumulado_recursivo(capital_inicial, tasa_interes, años - 1)
    
    # Aplicar interés: capital * (1 + tasa/100)
    capital_actual = capital_año_anterior * (1 + tasa_interes / 100)
    
    return capital_actual

def capital_acumulado_formula(capital_inicial, tasa_interes, años):
    return capital_inicial * (1 + tasa_interes / 100) ** años

# Ejemplos de uso
capital = 1000  # $1000
tasa = 5        # 5% anual
periodo = 3     # 3 años

resultado_recursivo = capital_acumulado_recursivo(capital, tasa, periodo)
resultado_formula = capital_acumulado_formula(capital, tasa, periodo)

print(f"Capital inicial: ${capital}")
print(f"Tasa de interés: {tasa}% anual")
print(f"Periodo: {periodo} años")
print(f"Capital acumulado (recursivo): ${resultado_recursivo:.2f}")
print(f"Capital acumulado (fórmula): ${resultado_formula:.2f}")