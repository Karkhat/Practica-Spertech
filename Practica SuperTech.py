# Paso 1: Definir los valores de la tasa de cambio del euro o dolar
tipo_cambio_eur_a_mxn = 23.70
tipo_cambio_usd_a_mxn = 20.75   
# Paso 2: Solicitar al usuario que defina el tipo de cambio que necesita calcular (euro a mxn o dolar a mxn)
print("Por favor escoja en tipo de cambio de necesita calcular (eur/mxn) o (usd/mxn)")
tipo_conversion = input("Ingrese el tipo de cambio (eur/mxn o usd/mxn): ").strip().lower()  
# Paso 3: Solicitar al usuario que ingrerse el valor en euro o dolar de la compra realizada
monto_a_convertir = float(input("Por favor, indique el monto que desea convertir: "))
# Paso 4: Realizar la conversion de acuerdo al tipo de cambio correspondiente
if tipo_conversion == "eur":
    resultado = monto_a_convertir * tipo_cambio_eur_a_mxn
    print(f"El valor de la conversión de EUR a MXN es: {resultado}")    
elif tipo_conversion == "usd":
    resultado = monto_a_convertir * tipo_cambio_usd_a_mxn
    print(f"El valor de la conversión de USD a MXN es: {resultado}")
else:
    print("Tipo de cambio no válido. Por favor, ingrese 'eur/mxn' o 'usd/mxn'.")
# Fin del programa
print("Fin del programa")