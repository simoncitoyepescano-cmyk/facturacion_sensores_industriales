from src.controller.cliente_controller import ClienteController
try:
    # 1. Probar la conexión
    conexion = ClienteController.obtener_conexion()
    conexion.close()
    print("Conexión exitosa a PostgreSQL")

    # 2. Crear la tabla si no existe
    ClienteController.crear_tabla()

    ClienteController.eliminar_tabla("FAC-001")

except Exception as error:
    print("Error durante la prueba:", error)

