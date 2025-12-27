"""
📌 Descripción
    Crear un programa que evalúe la situación financiera de una persona según su ingreso y gasto mensual.
📋 Requisitos
    Pedir:
        -Ingreso mensual
        -Gasto mensual
        -Calcular el balance
    Mostrar:
        -“Buen manejo”
        -“En riesgo”
        -“Déficit”
    Usar condicionales correctamente
    Mensajes claros y profesionales

🧭 Reglas del negocio
    Si ingreso ≥ gasto → “Buen manejo”
    Si ingreso < gasto ,pero diferencia ≤ 300 → “En riesgo”
    Si gasto > ingreso por más de 300 → “Déficit”
"""
#Pedir datos al usuario
print("---EVALUADOR DE GASTOS PERSONAL---")
ingreso = int(input("Ingreso: "))
gasto_mes = int(input("Gasto: "))
print("----------------------------------")

#validar que no sean valores negativos
if ingreso < 0 or gasto_mes < 0:
    print("Ingreso o gasto incorrecto")
    exit()

#Cálculo del balance
balance = ingreso - gasto_mes

#mostrar balance
print(f"Su balance es ${balance}")

#evalucion
if balance >= 0:
    print("Buen manejo financiero")
elif balance >= -300:
    print("En riesgo financiero")
else:
    print("Déficit financiero")