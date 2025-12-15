# MÓDULO DE CONSTANTES
STOCK_INICIAL = 50
PUNTO_REPOSICION = 10
OPCION_FINALIZAR = -1

# funciones
def procesar_venta(stock_actual, cantidad_vendida):
    if cantidad_vendida <= 0:
        return stock_actual, False, "Cantidad vendida debe ser positiva."

    if stock_actual - cantidad_vendida >= 0:
        nuevo_stock = stock_actual - cantidad_vendida
        mensaje = f"Venta procesada: {cantidad_vendida} unidades. Stock restante: {nuevo_stock}"
        return nuevo_stock, True, mensaje
    else:
        mensaje = f"Venta rechazada: Insuficiente stock ({stock_actual} disponibles)."
        return stock_actual, False, mensaje

def verificar_reposicion(stock_actual):
    return stock_actual <= PUNTO_REPOSICION

def control_inventario_reposicion():

    stock_actual = STOCK_INICIAL
    ventas_procesadas = 0
    alerta_reposicion = None

    print("---Control de Inventario con Reposición---")
    print(f"Stock Inicial: {stock_actual} unidades.")
    print(f"Punto de Reposición: {PUNTO_REPOSICION} unidades.")
    print(f"Ingrese {OPCION_FINALIZAR} para detener la simulación de ventas.")

    # Bucles
    while True:
        try:
            entrada = input("\nIngrese cantidad vendida hoy (o -1 para terminar): ").strip()
            cantidad_vendida = int(entrada)
            if cantidad_vendida == OPCION_FINALIZAR:
                print("\nSimulación de ventas finalizada por el usuario.")
                break
            
            if cantidad_vendida < 0:
                print("La cantidad vendida no puede ser negativa (excepto para finalizar).")
                continue
                
        except ValueError:
            print("Error: Entrada inválida. Debe ingresar un número entero.")
            continue
        nuevo_stock, exito_venta, mensaje_registro = procesar_venta(stock_actual, cantidad_vendida)
        print(mensaje_registro)
        
        if exito_venta:
            stock_actual = nuevo_stock
            ventas_procesadas += 1
        if exito_venta and verificar_reposicion(stock_actual):
            alerta_reposicion = f"!!! Aviso de Reposición Urgente !!! Stock actual ({stock_actual}) es menor o igual al punto de reposición ({PUNTO_REPOSICION})."
            print("\n" + alerta_reposicion)
            break # Detener el proceso de ventas

    mostrar_resultados_inventario(STOCK_INICIAL, stock_actual, ventas_procesadas, alerta_reposicion)

def mostrar_resultados_inventario(stock_inicio, stock_final, total_ventas, alerta):

    print("\n---RESUMEN FINAL DE INVENTARIO---")
    print(f"Stock Inicial: {stock_inicio}")
    print(f"Ventas Válidas Procesadas: {total_ventas}")
    print(f"Stock Final Restante: {stock_final}")
    
    print("\n---ESTADO DE REPOSICIÓN---")
    if alerta:
        print(alerta)
    else:
        print(f"No se activó la alerta de reposición. El stock final es mayor a {PUNTO_REPOSICION} unidades.")
    print("--------------------------------")


#Codigo
if __name__ == "__main__":
    control_inventario_reposicion()