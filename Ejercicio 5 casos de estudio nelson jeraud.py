# MÓDULO DE CONSTANTES
OPCION_FINALIZAR = 'FIN'
UMBRAL_DESCUENTO_MAYOR = 1000.0
UMBRAL_DESCUENTO_MENOR = 500.0
TASA_DESCUENTO_MAYOR = 0.10  # 10%
TASA_DESCUENTO_MENOR = 0.05   # 5%

# funciones
def calcular_subtotal_item(precio, cantidad):
    return precio * cantidad

def aplicar_descuento(subtotal):
    monto_descuento = 0.0
    porcentaje_aplicado = 0.0
    registro = "No se aplicó descuento por volumen de ventas."

    if subtotal > UMBRAL_DESCUENTO_MAYOR:
        monto_descuento = subtotal * TASA_DESCUENTO_MAYOR
        porcentaje_aplicado = TASA_DESCUENTO_MAYOR
        registro = f"Descuento aplicado: 10% (Subtotal > ${UMBRAL_DESCUENTO_MAYOR:.2f})."
    elif subtotal > UMBRAL_DESCUENTO_MENOR:
        monto_descuento = subtotal * TASA_DESCUENTO_MENOR
        porcentaje_aplicado = TASA_DESCUENTO_MENOR
        registro = f"Descuento aplicado: 5% (Subtotal > ${UMBRAL_DESCUENTO_MENOR:.2f})."
    
    return monto_descuento, porcentaje_aplicado, registro

# MÓDULOS DESCUENTOS
def calcular_descuentos_por_volumen():
    subtotal_compra = 0.0
    item_contador = 0

    print("---Cálculo de Descuentos por Volumen de Ventas ---")
    print("Ingrese 'FIN' en la cantidad o precio para finalizar la compra.")

    # Bucles
    while True:
        try:
            entrada_precio = input(f"\nItem #{item_contador + 1} - Precio unitario (o '{OPCION_FINALIZAR}'): ").strip().upper()
            if entrada_precio == OPCION_FINALIZAR:
                break
                
            precio_unitario = float(entrada_precio)
            if precio_unitario <= 0:
                print("El precio debe ser positivo. Intente de nuevo.")
                continue

            entrada_cantidad = input(f"Item #{item_contador + 1} - Cantidad: ").strip().upper()
            if entrada_cantidad == OPCION_FINALIZAR:
                break
                
            cantidad = int(entrada_cantidad)
            if cantidad <= 0:
                print("La cantidad debe ser un entero positivo. Intente de nuevo.")
                continue

            subtotal_item = calcular_subtotal_item(precio_unitario, cantidad)
            subtotal_compra += subtotal_item
            item_contador += 1
            print(f"Subtotal acumulado: ${subtotal_compra:.2f}")

        except ValueError:
            print("Error: Entrada inválida. Asegúrese de ingresar números válidos.")
            continue
    
    if item_contador == 0:
        print("\nCompra finalizada. No se agregaron productos.")
        return

    descuento_monto, _, registro_descuento = aplicar_descuento(subtotal_compra)  
    monto_final_a_pagar = subtotal_compra - descuento_monto
    mostrar_resultados_descuento(subtotal_compra, descuento_monto, monto_final_a_pagar, registro_descuento)

#RESULTADOS
def mostrar_resultados_descuento(subtotal, descuento, monto_final, registro):

    print("\n--- RESUMEN DE COMPRA FINAL ---")
    print(f"1. Subtotal de la Compra: ${subtotal:.2f}")
    print(f"2. Descuento Aplicado: ${descuento:.2f}")
    print(f"3. Monto Final a Pagar: ${monto_final:.2f}")
    
    print("\n--- REGISTRO DEL DESCUENTO ---")
    print(registro)
    print("-------------------------------")


#Codigo 
if __name__ == "__main__":
    calcular_descuentos_por_volumen()