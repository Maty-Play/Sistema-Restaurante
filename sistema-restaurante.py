# ________________________________________
# Requerimientos
# 1. Validación del cliente
# Solicitar:
# •	Nombre → entre 3 y 20 caracteres 
# •	Rut (opcional si quieres exigirlo) → largo mínimo 8 caracteres 
# Si no cumple, volver a pedir los datos.
# ________________________________________
# 2. Menú principal
# Mostrar continuamente el siguiente menú:
# 1. Agregar pedido
# 2. Ver resumen
# 3. Descargar boleta
# 4. Salir
# Validar que la opción ingresada sea correcta (1–4).
# ________________________________________
# 3. Agregar pedido
# Mostrar:
# 1. Hamburguesa ($5000)
# 2. Pizza ($8000)
# 3. Ensalada ($4000)
# •	Validar opción (1–3) 
# •	Pedir cantidad (entre 1 y 10) 
# •	Guardar los pedidos (pueden usar listas o variables simples) 
# ________________________________________
# 4. Ver resumen
# Mostrar:
# •	Nombre del cliente 
# •	Productos agregados 
# •	Cantidades 
# •	Total acumulado 
# ________________________________________
# 5. Descargar boleta 🧾
# Cuando el usuario seleccione esta opción:
# •	Generar un archivo de texto (por ejemplo: boleta.txt) 
# •	El archivo debe contener: 
# Ejemplo:
# --- BOLETA RESTAURANTE ---

# Cliente: Juan Perez

# Detalle:
# Hamburguesa x2 = $10000
# Pizza x1 = $8000

# TOTAL: $18000

# Gracias por su compra
# 🔹 Validaciones:
# •	No permitir descargar boleta si no hay pedidos 
# •	Confirmar antes de generar (S/N) 
# ________________________________________
# 6. Salir
# Finaliza el programa

import os
os.system("cls")

# Variables globales iniciales
pedido = False
total_acumulado = 0
detalle_pedido = ""

# 1. Registro inicial (Se pide solo una vez)
while True:
    nombre = input("Ingrese su nombre (3-10 caracteres): ")
    rut = input("Ingrese su rut (mínimo 8 caracteres): ")
    # Se usa len() para validar la longitud del string
    if 3 <= len(nombre) <= 10 and len(rut) >= 8:
        break
    else:
        print("Datos invalidos, intentelo nuevamente")

# 2. Bucle principal del Menú
while True:
    print("\n----------- MENU ----------")
    print("1. Agregar pedido")
    print("2. Ver resumen")
    print("3. Descargar boleta")
    print("4. Salir")
    
    try:
        opcion = int(input("Ingrese una opcion (1-4): "))
        
        # Lógica de opciones
        if opcion == 1:
            print("\n---------- SEGUNDO MENU ----------")
            print("1. Hamburguesa -> $5000\n2. Pizza -> $8000\n3. Ensalada -> $4000")
            producto = int(input("Ingrese una de las opciones(1-3): "))
            
            if 1 <= producto <= 3:
                cantidad = int(input("Ingrese la cantidad de productos(1-10): "))
                if 1 <= cantidad <= 10:
                    nombre_producto = ""
                    precio = 0
                    if producto == 1:
                        nombre_producto = "Hamburguesa"
                        precio = 5000
                    elif producto == 2:
                        nombre_producto = "Pizza"
                        precio = 8000
                    else:
                        nombre_producto = "Ensalada"
                        precio = 4000
                    
                    subtotal = precio * cantidad
                    detalle_pedido += f"{nombre_producto} x {cantidad} = ${subtotal}\n"
                    total_acumulado += subtotal
                    pedido = True
                    print("¡Pedido Agregado!")
                else:
                    print("Cantidad Invalida (1-10)")
            else:
                print("El producto no existe")
                    
        elif opcion == 2:
            if not pedido:
                print("No hay pedidos registrados")
            else:
                print(f"\nResumen para {nombre}")
                print(detalle_pedido)
                print(f"Total Acumulado = ${total_acumulado}")
                
        elif opcion == 3:
            if not pedido:
                print("No hay pedidos registrados")
            else:
                confirmar = input("¿Desea descargar la Boleta en archivo? (S/N): ").lower()
                if confirmar == "s":
                    print("---------- BOLETA RESTAURANTE----------\n")
                    print(f"Cliente: {nombre}\n")
                    print(detalle_pedido)
                    print(f"Total: ${total_acumulado}\n")
                    print("¡Gracias por su Compra! :D")     
        elif opcion == 4:
            print("Saliendo del programa......")
            break
        else:
            print("Opcion Invalida")
            
    except:
        print("Error: Solo debe ingresar números enteros en el menú")