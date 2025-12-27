"""
-Descripción: Crea un programa que calcule el gasto total mensual de una persona a partir de varios gastos ingresados por el usuario.

-Requisitos:
    + Pedir al usuario:
        + Gasto en comida
        + Gasto en transporte
        + Gasto en servicios
    + Calcular el total
    + Mostrar el resultado claramente
    + Usar variables con nombres claros
    + Código limpio (nada de todo en una línea)

Pasos sugeridos:
    + Pedir cada gasto por separado
    + Convertir los datos a números
    + Sumar los gastos
    + Mostrar el total
"""

#Resolucion
#saludo
print("HOLA, BIENVENIDO A TU CALCULADORA DE GASTOS TOTALES MENSUALES")

#Pedimos gastos del usuario
presupuesto = float(input("Ingrese su presupuesto: "))
gastos_comida = float(input("Ingrese su gasto comida: "))
gastos_transporte = float(input("Ingrese su gasto transporte: "))
gastos_servicios = float(input("Ingrese su gasto servicios: "))

#calculo del total
total_mensual = gastos_comida + gastos_transporte + gastos_servicios

#Ver si supera el presupuesto y mostramos el resultado
print("\n------------------------------------------------------------------")
if total_mensual > presupuesto:
    print("Has excedido tu presupuesto \nSu gasto total del mes es de: $",total_mensual, "supera su presupuesto de: $",presupuesto)
else:
    print("Estas dentro del presupuesto \nSu gasto total del mes es de: $",total_mensual, ",excelente no supera su presupuesto de: $",presupuesto)

print("------------------------------------------------------------------")


















