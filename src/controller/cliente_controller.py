import psycopg2
import SecretConfig
from src.model.logica_sensores import Cliente,Factura

class ClienteController:

    @staticmethod
    def obtener_conexion():
        return psycopg2.connect(
            database=SecretConfig.database,
            user=SecretConfig.user,
            password=SecretConfig.password,
            host=SecretConfig.host,
            port=SecretConfig.port,
            sslmode="require")
        

    @staticmethod
    def crear_tabla_clientes():
        conexion = None
        cursor = None

        try:
            conexion = ClienteController.obtener_conexion()
            cursor = conexion.cursor()

            cursor.execute("""
            CREATE TABLE IF NOT EXISTS clientes (
            nit VARCHAR(30) PRIMARY KEY,
            nombre_cliente VARCHAR(100) NOT NULL);""")

            conexion.commit()
            print("Tabla clientes creada correctamente.")

        except Exception as error:
            if conexion:
                conexion.rollback()
            print("Error al crear la tabla de clientes:", error)
            raise

        finally:
            if cursor:
                cursor.close()
            if conexion:
                conexion.close()

    @staticmethod
    def crear_tabla_facturas():
        conexion = None
        cursor = None

        try:
            conexion = ClienteController.obtener_conexion()
            cursor = conexion.cursor()

            cursor.execute("""
            CREATE TABLE IF NOT EXISTS facturas (
            numero_factura SERIAL PRIMARY KEY,
            nit VARCHAR(30) NOT NULL,
            numero_servicios INTEGER NOT NULL,
            precio_sensor NUMERIC(12,2) NOT NULL,
            iva NUMERIC(12,2) NOT NULL,
            valor_total NUMERIC(12,2) NOT NULL,
            fecha TIMESTAMP DEFAULT CURRENT_TIMESTAMP,

            FOREIGN KEY (nit) REFERENCES clientes(nit));""")
            #TABLA DE LA QUE VIENE 

            conexion.commit()
            print("Tabla facturas creada correctamente.")

        except Exception as error:
            if conexion:
                conexion.rollback()
            print("Error al crear la tabla de facturas:", error)
            raise

        finally:
            if cursor:
                cursor.close()
            if conexion:
                conexion.close()

    @staticmethod
    def eliminar_tabla_clientes():
        conexion = None
        cursor = None

        try:
            conexion = ClienteController.obtener_conexion()
            cursor = conexion.cursor()

            cursor.execute("DROP TABLE IF EXISTS clientes;")

            conexion.commit()
            print("Tabla clientes eliminada correctamente.")

        except Exception as error:
            if conexion:
                conexion.rollback()
            print("Error al eliminar la tabla:", error)
            raise

        finally:
            if cursor:
                cursor.close()
            if conexion:
                conexion.close()

    @staticmethod
    def eliminar_tabla_facturas():
        conexion = None
        cursor = None

        try:
            conexion = ClienteController.obtener_conexion()
            cursor = conexion.cursor()

            cursor.execute("DROP TABLE IF EXISTS facturas;")

            conexion.commit()
            print("Tabla facturas eliminada correctamente.")

        except Exception as error:
            if conexion:
                conexion.rollback()
            print("Error al eliminar la tabla:", error)
            raise

        finally:
            if cursor:
                cursor.close()
            if conexion:
                conexion.close()

#FUNCIONES CLIENTES
    @staticmethod
    def insertar_cliente(cliente: Cliente):
        conexion = None
        cursor = None

        try:
            conexion = ClienteController.obtener_conexion()
            cursor = conexion.cursor()

            cursor.execute("""INSERT INTO clientes (nit,nombre_cliente)VALUES (%s, %s);""",(cliente.nit,cliente.nombre_cliente,))

            conexion.commit()
            print("Cliente insertado correctamente.")
            return True

        except Exception as error:
            if conexion:
                conexion.rollback()
            print("Error al insertar el cliente:", error)
            raise

        finally:
            if cursor:
                cursor.close()
            if conexion:
                conexion.close()

    @staticmethod
    def buscar_cliente(nit: str):
        conexion = None
        cursor = None

        try:
            conexion = ClienteController.obtener_conexion()
            cursor = conexion.cursor()

            cursor.execute("""SELECT nit, nombre_cliente FROM clientes WHERE nit = %s; """, (nit,))

            resultado = cursor.fetchone()

            if resultado:
                cliente = Cliente(resultado[0], resultado[1])
                print("Cliente encontrado:", cliente.nombre_cliente)
                return cliente

            print("No se encontró el cliente.")
            return None

        except Exception as error:
            print("Error al buscar el cliente:", error)
            raise

        finally:
            if cursor:
                cursor.close()
            if conexion:
                conexion.close()

    @staticmethod
    def eliminar_cliente(nit: str):
        conexion = None
        cursor = None

        try:
            conexion = ClienteController.obtener_conexion()
            cursor = conexion.cursor()

            cursor.execute("""DELETE FROM clientes WHERE nit = %s; """, (nit,))

            conexion.commit()

            #SI EL CURSOR.ROWCOUNT > 0 ES PORQUE ENCONTRO A UN CLIENTE CON ESE NIT Y LO VA A ELIMINAR
            if cursor.rowcount > 0:
                print("Cliente eliminado correctamente.")
                return True

            #EL CURSOR.ROWCOUNT = 0 ENTONCES NO ELIMINA
            print("No se encontró el cliente.")
            return False

        except Exception as error:
            if conexion:
                conexion.rollback()
            print("Error al eliminar el cliente:", error)
            raise

        finally:
            if cursor:
                cursor.close()
            if conexion:
                conexion.close()

#FUNCIONES FACTURAS
    @staticmethod
    def insertar_factura(factura: Factura):
        conexion = None
        cursor = None

        try:
            conexion = ClienteController.obtener_conexion()
            cursor = conexion.cursor()

            porcentaje_iva = 19 / 100  #VALOR FIJO PUESTO POR LA EMPRESA
            iva = porcentaje_iva * (factura.numero_servicios * factura.precio_sensor)
            valor_total = (factura.numero_servicios * factura.precio_sensor) + iva

            cursor.execute("""INSERT INTO facturas (nit,numero_servicios,precio_sensor,iva,valor_total) VALUES (%s, %s, %s, %s, %s);""",(factura.cliente.nit,factura.numero_servicios,factura.precio_sensor,iva,valor_total))

            conexion.commit()
            print(f"Factura insertada a: {factura.cliente.nombre_cliente} con nit:{factura.cliente.nit}")
            return True

        except Exception as error:
            if conexion:
                conexion.rollback()
            print("Error al insertar la factura", error)
            raise

        finally:
            if cursor:
                cursor.close()
            if conexion:
                conexion.close()

    @staticmethod
    def buscar_factura_por_numero(numero_factura: int):
        conexion = None
        cursor = None

        try:
            conexion = ClienteController.obtener_conexion()
            cursor = conexion.cursor()

            cursor.execute("""
                SELECT numero_factura, nit, numero_servicios,precio_sensor, iva, valor_total, fecha FROM facturas WHERE numero_factura = %s; """, (numero_factura,))

            resultado = cursor.fetchone()

            if resultado:
                cliente = ClienteController.buscar_cliente(resultado[1])

                factura = Factura(cliente,resultado[2],resultado[3],resultado[0],resultado[4],resultado[5],resultado[6])

                print("Factura encontrada correctamente.")
                print(factura.detalles_compra())

                return factura

            print("No se encontró la factura.")
            return None

        except Exception as error:
            print("Error al buscar la factura:", error)
            raise

        finally:
            if cursor:
                cursor.close()
            if conexion:
                conexion.close()


   
    @staticmethod
    def listar_facturas_cliente(nit: str):

        conexion = None
        cursor = None

        try:
            # Buscar primero el cliente
            cliente = ClienteController.buscar_cliente(nit)

            if cliente is None:
                print("No existe un cliente con ese NIT.")
                return []

            # Abrir conexión para consultar las facturas
            conexion = ClienteController.obtener_conexion()
            cursor = conexion.cursor()

            cursor.execute("""
                SELECT numero_factura, nit, numero_servicios,
                    precio_sensor, iva, valor_total, fecha
                FROM facturas
                WHERE nit = %s;
            """, (nit,))

            resultados = cursor.fetchall()

            lista_facturas = []

            for resultado in resultados:

                factura = Factura(
                    cliente,
                    resultado[2],
                    resultado[3],
                    resultado[0],
                    resultado[4],
                    resultado[5],
                    resultado[6]
                )

                lista_facturas.append(factura)

            print(f"Se encontraron {len(lista_facturas)} facturas.")

            return lista_facturas

        except Exception as error:
            print("Error al listar las facturas del cliente:", error)
            raise

        finally:
            if cursor:
                cursor.close()

            if conexion:
                conexion.close()

    @staticmethod
    def sumar_facturas_cliente(nit: str):
        conexion = None
        cursor = None

        try:
            conexion = ClienteController.obtener_conexion()
            cursor = conexion.cursor()

            cursor.execute("""SELECT SUM(valor_total) FROM facturas WHERE nit = %s; """, (nit,))

            resultado = cursor.fetchone()

            if resultado[0] is not None:
                total_facturado = resultado[0]

                print(f"Total facturado al cliente con NIT {nit}: ${total_facturado}")
                return total_facturado

            print("El cliente no tiene facturas registradas.")
            return 0

        except Exception as error:
            print("Error al sumar las facturas del cliente:", error)
            raise

        finally:
            if cursor:
                cursor.close()
            if conexion:
                conexion.close()
