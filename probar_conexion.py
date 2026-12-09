from src.controller.cliente_controller import ClienteController

try:
    # 1. Probar la conexión
    conexion = ClienteController.obtener_conexion()
    conexion.close()

    print("Conexión exitosa a PostgreSQL")

    # 2. Verificar o crear las tablas
    ClienteController.crear_tabla_clientes()
    ClienteController.crear_tabla_facturas()
    ClienteController.crear_tabla_abonos()
    ClienteController.crear_tabla_pagos()

    print("\nTodas las tablas fueron verificadas correctamente.")

except Exception as error:
    print("Error durante la prueba:", error)
