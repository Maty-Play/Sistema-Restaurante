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
flag = True
pedido = False
total_acumulado = 0
detalle_pedido = ""
while flag:
    
    print("----------- MENU ----------")
    print("1. Agregar pedido")
    print("2. Ver resumen")
    print("3. Descargar boleta")
    print("4. Salir")
    
    while True:
        try:
            opcion = int(input("Ingrese una opcion(1-4): "))
            
            if opcion >= 1 and opcion <= 4:
                break
            else:
                print("¡ERROR! Opcion invalida, intente nuevamente ")
                
        except:
            print("Solo variables numericas")
        
        if opcion == 5:
            break
        
    while True:
        
        nombre = input("Ingrese su nombre(3-10 caracteres): ")
        rut = input("Ingrese su rut(maximo de 8 caracteres): ")
        if 3 <= len(nombre) <= 10 and rut == 8:
            break
        else:
            print("Datos invalidos, intentelo nuevamente")
    
    while True:
        if opcion == 1:
            print("---------- SEGUNDO MENU ----------\n1. Hamburguesa -> $5000\n2. Pizza -> $8000\n3. Ensalada -> $4000")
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
                
                



# import os

# # --- 1. Validación del cliente ---
# while True:
#     nombre = input("Ingrese nombre (3-20 caracteres): ")
#     rut = input("Ingrese RUT (mínimo 8 caracteres): ")
#     if 3 <= len(nombre) <= 20 and len(rut) >= 8:
#         break
#     print("Datos inválidos. Intente nuevamente.")

# # --- Variables simples para el pedido ---
# detalle_pedido = ""
# total_acumulado = 0
# pedido_realizado = False

# flag = True
# while flag:
#     print("\n----------- MENÚ PRINCIPAL -----------")
#     print("1. Agregar pedido")
#     print("2. Ver resumen")
#     print("3. Descargar boleta")
#     print("4. Salir")
    
#     try:
#         opcion = int(input("Seleccione una opción (1-4): "))
        
#         if opcion == 1:
#             print("\n1. Hamburguesa ($5000)\n2. Pizza ($8000)\n3. Ensalada ($4000)")
#             prod = int(input("Seleccione producto (1-3): "))
            
#             if 1 <= prod <= 3:
#                 cant = int(input("Ingrese cantidad (1-10): "))
#                 if 1 <= cant <= 10:
#                     nombre_prod = ""
#                     precio_unitario = 0
                    
#                     if prod == 1:
#                         nombre_prod = "Hamburguesa"
#                         precio_unitario = 5000
#                     elif prod == 2:
#                         nombre_prod = "Pizza"
#                         precio_unitario = 8000
#                     else:
#                         nombre_prod = "Ensalada"
#                         precio_unitario = 4000
                    
#                     subtotal = precio_unitario * cant
#                     # Acumulamos el detalle en una sola variable de texto
#                     detalle_pedido += f"{nombre_prod} x{cant} = ${subtotal}\n"
#                     total_acumulado += subtotal
#                     pedido_realizado = True
#                     print("¡Pedido agregado!")
#                 else:
#                     print("Cantidad inválida (1-10).")
#             else:
#                 print("Producto no existe.")

#         elif opcion == 2:
#             if not pedido_realizado:
#                 print("No hay pedidos registrados.")
#             else:
#                 print(f"\n--- Resumen para {nombre} ---")
#                 print(detalle_pedido)
#                 print(f"TOTAL ACUMULADO: ${total_acumulado}")

#         elif opcion == 3:
#             if not pedido_realizado:
#                 print("Error: No hay pedidos para descargar.")
#             else:
#                 confirmar = input("¿Desea generar la boleta? (S/N): ").upper()
#                 if confirmar == 'S':
#                     # --- Manejo de archivos con variables ---
#                     with open("boleta.txt", "w") as f:
#                         f.write("--- BOLETA RESTAURANTE ---\n\n")
#                         f.write(f"Cliente: {nombre}\n\nDetalle:\n")
#                         f.write(detalle_pedido)
#                         f.write(f"\nTOTAL: ${total_acumulado}\n\nGracias por su compra")
#                     print("Boleta guardada en 'boleta.txt'.")

#         elif opcion == 4:
#             print("Saliendo...")
#             flag = False
#         else:
#             print("Opción inválida.")
            
#     except ValueError:
#         print("Entrada inválida. Ingrese un número.")








