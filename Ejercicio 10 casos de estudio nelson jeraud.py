# MÓDULO DE CONSTANTES
UMBRAL_HORAS_MAYOR = 5
TARIFA_HORAS_MAYOR = 15.0  
TARIFA_HORAS_MENOR = 10.0   
HORAS_FINALIZAR = -1

# Funciones
def determinar_tarifa(horas_extra):


    if horas_extra > UMBRAL_HORAS_MAYOR:
        return TARIFA_HORAS_MAYOR

    else:
        return TARIFA_HORAS_MENOR

def calcular_bonificacion_empleado(horas_extra):

    tarifa = determinar_tarifa(horas_extra)
    return horas_extra * tarifa


def calcular_bonificaciones_nomina():

    monto_total_bonificacion = 0.0 
    cantidad_empleados_bonificados = 0 

    print("---Cálculo de Bonificaciones por Horas Extra---")
    print(f"Tarifa mayor (${TARIFA_HORAS_MAYOR:.2f}) si > {UMBRAL_HORAS_MAYOR} horas; Tarifa menor (${TARIFA_HORAS_MENOR:.2f}) si <= {UMBRAL_HORAS_MAYOR} horas.")
    print(f"Ingrese {HORAS_FINALIZAR} para terminar el proceso.")

    # Bucles
    while True:
        try:
            entrada = input("\nIngrese horas extra trabajadas (-1 para terminar): ").strip()

            horas_extra = int(entrada)
            
            if horas_extra < 0:
                if horas_extra == HORAS_FINALIZAR:
                    break
                else:
                    print("La entrada negativa es la señal de terminación.")
                    break
            
            if horas_extra == 0:
                print("El empleado no recibe bonificación por 0 horas extra.")
                continue

        except ValueError:
            print("Error: Entrada inválida. Debe ingresar un número entero.")
            continue
        
        bonificacion_actual = calcular_bonificacion_empleado(horas_extra)  
        monto_total_bonificacion += bonificacion_actual
        cantidad_empleados_bonificados += 1
        
        print(f"Bonificación calculada: ${bonificacion_actual:.2f} (por {horas_extra} horas).")

    mostrar_resultados_bonificacion(monto_total_bonificacion, cantidad_empleados_bonificados)

def mostrar_resultados_bonificacion(monto_total, total_empleados):
    """
    Muestra los resultados finales de la simulación.
    """
    print("\n--- RESUMEN FINAL DE NÓMINA ---")
    print(f"Cantidad de Empleados que Recibieron Bonificación: {total_empleados}")
    print(f"Monto Total de Bonificación Pagada: ${monto_total:.2f}")
    print("--------------------------------")
# codigo
if __name__ == "__main__":
    calcular_bonificaciones_nomina()