"""
📌 Descripción
    Crear un programa que permita registrar gastos diarios durante N días y mostrar estadísticas básicas.

📋 Requisitos
    -Preguntar cuántos días registrar
    -Pedir el gasto de cada día
    -Calcular:
        -Gasto total
        -Gasto promedio
    -Mostrar resultados claros
    -Usar un bucle correctamente

🧭 Pasos sugeridos
    -Pedir número de días
    -Inicializar acumulador
    -Repetir lectura de gastos
    -Calcular total y promedio
    -Mostrar resultados
"""
print("-----BIENVENIDO A TU REGISTRO DE GASTOS DIARIOS-----\n")

# Permitir repetir el programa
while True:

    # Pedir datos al usuario
    dias = int(input("Ingrese el numero de dias: "))
    total = 0
    mayor_gasto = 0
    dia_mayor_gasto = 0
    print()

    # iniciamos el bucle
    for i in range(1, dias + 1):
        gastos = float(input(f"Ingrese sus gastos del dia {i} : $"))

        # Ignorar gastos negativos
        if gastos < 0:
            print("Gasto negativo ignorado, intente nuevamente.")
            continue

        total += gastos

        # Mostrar el día con mayor gasto
        if gastos > mayor_gasto:
            mayor_gasto = gastos
            dia_mayor_gasto = i

    # Sacamos el promedio
    promedio = total / dias

    print("\n----------------------------------------------------")

    # Mejorar mensajes de salida
    print(f"El total gastado es: ${total:.2f}")
    print(f"El promedio diario es: ${promedio:.2f}")
    print(f"El mayor gasto fue el dia {dia_mayor_gasto} con ${mayor_gasto:.2f}")

    # Preguntar si desea repetir el programa
    repetir = input("\n¿Desea repetir el programa? (s/n): ").lower()
    if repetir != "s":
        print("\nPrograma finalizado. Buen control financiero 💰")
        break








