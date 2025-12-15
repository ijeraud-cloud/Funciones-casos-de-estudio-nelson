# MÓDULO DE CONSTANTES
META_MENSUAL = 5000.0

# MÓDULO DE PROCESAMIENTO PRINCIPAL
def verificar_meta_cumplida(monto_ventas):
    return monto_ventas >= META_MENSUAL

def generar_felicitacion(monto_ventas, vendedor_id):
    return f"¡Felicidades! Vendedor #{vendedor_id} superó la meta con {monto_ventas:.2f}"


def verificar_metas_ventas():


    total_vendedores_procesados = 0
    vendedores_con_meta = 0
    registro_felicitaciones = []

    print("---Verificación de Cumplimiento de Metas de Ventas---")
    print(f"Meta Mensual Predefinida: ${META_MENSUAL:.2f}")
    print("Ingrese 0 o un valor negativo para terminar la simulación.")

    # Bucle
    while True:
        try:
            entrada = input("\nIngrese monto de ventas alcanzado (0 o Negativo para terminar): ").strip()
            
            monto_ventas = float(entrada)
            
            if monto_ventas <= 0:
                break
                
            total_vendedores_procesados += 1
            
            if verificar_meta_cumplida(monto_ventas):
                vendedores_con_meta += 1
                
                felicitacion = generar_felicitacion(monto_ventas, total_vendedores_procesados)
                registro_felicitaciones.append(felicitacion)
                print("Meta cumplida. Registrando felicitación.")
            else:
                print("Meta no alcanzada.")
                
        except ValueError:
            print("Error: Entrada inválida. Debe ingresar un número.")
            continue

    mostrar_resultados_metas(total_vendedores_procesados, vendedores_con_meta, registro_felicitaciones)

#Resultados
def mostrar_resultados_metas(total_procesados, meta_cumplida, registro):
    """
    Muestra los resultados finales del procesamiento de metas.
    """
    print("\n--- RESUMEN FINAL DE METAS DE VENTAS ---")
    print(f"Total de Vendedores Procesados: {total_procesados}")
    print(f"Vendedores con Meta Cumplida: {meta_cumplida}")
    print("-----------------------------------------")
    
    print("\n--- REGISTRO DE FELICITACIONES ---")
    if registro:
        for mensaje in registro:
            print(f"- {mensaje}")
    else:
        print("Ningún vendedor alcanzó la meta.")
    print("----------------------------------")


#Codigo
if __name__ == "__main__":
    verificar_metas_ventas()