# MÓDULO DE CONSTANTES
EDAD_MINIMA_OBJETIVO = 25
EDAD_MAXIMA_OBJETIVO = 45
EDAD_FINALIZAR = 0

# Funciones
def esta_en_rango_objetivo(edad):
    return EDAD_MINIMA_OBJETIVO <= edad <= EDAD_MAXIMA_OBJETIVO

def generar_registro_edad(edad):
    return f"Participante de {edad} años registrado."

def recolectar_datos_encuesta():

    total_participantes = 0
    contador_publico_objetivo = 0
    suma_total_edades = 0
    registro_edades = []

    print("---Recolección de Datos de Encuestas de Mercado---")
    print(f"Rango demográfico clave: {EDAD_MINIMA_OBJETIVO} a {EDAD_MAXIMA_OBJETIVO} años.")
    print(f"Ingrese {EDAD_FINALIZAR} para detener la recolección.")

    # Bucles
    while True:
        try:
            entrada = input("\nIngrese edad del participante: ").strip()
            
            edad = int(entrada)
            if edad == EDAD_FINALIZAR:
                break
            
            if edad < EDAD_FINALIZAR:
                print("La edad no puede ser negativa. Intente de nuevo.")
                continue

            total_participantes += 1
            suma_total_edades += edad
            
            if esta_en_rango_objetivo(edad):
                contador_publico_objetivo += 1
                print(f"Clasificado como PÚBLICO OBJETIVO.")
            else:
                print("Fuera del rango objetivo.")
                
            registro_edades.append(generar_registro_edad(edad))

        except ValueError:
            print("Error: Entrada inválida. Debe ingresar un número entero.")
            continue

    mostrar_resultados_encuesta(total_participantes, contador_publico_objetivo, suma_total_edades, registro_edades)

def calcular_edad_promedio(suma_edades, total_participantes):
    if total_participantes == 0:
        return 0.0
    return suma_edades / total_participantes

def mostrar_resultados_encuesta(total, objetivo, suma, registro):
    promedio_edad = calcular_edad_promedio(suma, total)
    
    print("\n--- RESUMEN FINAL DE LA ENCUESTA ---")
    print(f"Total de Participantes Procesados: {total}")
    print(f"Contador de 'Público Objetivo' ({EDAD_MINIMA_OBJETIVO}-{EDAD_MAXIMA_OBJETIVO}): {objetivo}")
    print(f"Suma Total de las Edades: {suma}")
    print(f"Edad Promedio Calculada: {promedio_edad:.2f}")
    print("-------------------------------------")
    
    print("\n---REGISTRO DE EDADES---")
    if registro:
        for r in registro:
            print(f"- {r}")
    else:
        print("No se registraron participantes.")
    print("----------------------------")

#Codigo
if __name__ == "__main__":
    recolectar_datos_encuesta()