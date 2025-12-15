# MÓDULO DE CONSTANTES
UMBRAL_CRITICO = 90.0

# funciones
def verificar_uso_critico(porcentaje_uso):

    return porcentaje_uso > UMBRAL_CRITICO

def monitoreo_servidor():


    contador_alertas_criticas = 0
    cantidad_total_mediciones = 0
    registro_alertas = []

    print("---Monitoreo de Uso de Recursos de Servidor (CPU)---")
    print(f"Umbral Crítico de Alerta: {UMBRAL_CRITICO:.1f}%")
    print("Ingrese un valor negativo para detener el monitoreo.")

    # Bucles
    while True:
        try:
            entrada = input("\nIngrese porcentaje de uso de CPU (0-100%): ").strip()
            
            porcentaje_uso = float(entrada)
            

            if porcentaje_uso < 0:
                break
                
            if porcentaje_uso > 100:
                print("El porcentaje no puede ser mayor a 100. Intente de nuevo.")
                continue

            cantidad_total_mediciones += 1

            if verificar_uso_critico(porcentaje_uso):
                contador_alertas_criticas += 1
                mensaje = f"alerta: uso critico detectado: {porcentaje_uso:.1f}% (Medición #{cantidad_total_mediciones})"
                registro_alertas.append(mensaje)
                print("Uso critico registrado")
            else:
                print(f"Uso normal: {porcentaje_uso:.1f}%")
                
        except ValueError:
            print("Error: Entrada inválida. Debe ingresar un número.")
            continue

    mostrar_resultados_monitoreo(cantidad_total_mediciones, contador_alertas_criticas, registro_alertas)

#RESULTADOS
def mostrar_resultados_monitoreo(total_mediciones, total_alertas, registro):

    print("\n---RESUMEN FINAL DEL MONITOREO---")
    print(f"Cantidad Total de Mediciones Tomadas: {total_mediciones}")
    print(f"Contador de Alertas Críticas (Uso > {UMBRAL_CRITICO:.1f}%): {total_alertas}")
    print("-----------------------------------")
    
    print("\n---REGISTRO DE ALERTAS CRÍTICAS---")
    if registro:
        for alerta in registro:
            print(f"- {alerta}")
    else:
        print("No se registraron alertas críticas durante el monitoreo.")
    print("------------------------------------")


# Codigo
if __name__ == "__main__":
    monitoreo_servidor()