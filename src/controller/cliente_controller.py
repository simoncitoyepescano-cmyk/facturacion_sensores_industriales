
import psycopg2
from decimal import Decimal
import SecretConfig


class ClienteController:

    # ==========================================
    # CONEXION A LA BASE DE DATOS
    # ==========================================

    @staticmethod
    def obtener_conexion():
        return psycopg2.connect(
            host=SecretConfig.host,
            database=SecretConfig.database,
            user=SecretConfig.user,
            password=SecretConfig.password,
            port=SecretConfig.port,
            sslmode="require"
        )

    # ==========================================
    # CREAR TABLAS
    # ==========================================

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
                    nombre_cliente VARCHAR(100) NOT NULL
                );
            """)

            conexion.commit()
            print("Tabla clientes creada correctamente.")

        except Exception as error:
            if conexion:
                conexion.rollback()
            print("Error creando clientes:", error)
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
                    FOREIGN KEY (nit) REFERENCES clientes(nit)
                );
            """)

            conexion.commit()
            print("Tabla facturas creada correctamente.")

        except Exception as error:
            if conexion:
                conexion.rollback()
            print("Error creando facturas:", error)
            raise

        finally:
            if cursor:
                cursor.close()
            if conexion:
                conexion.close()

    @staticmethod
    def crear_tabla_abonos():
        conexion = None
        cursor = None

        try:
            conexion = ClienteController.obtener_conexion()
            cursor = conexion.cursor()

            cursor.execute("""
                CREATE TABLE IF NOT EXISTS abonos (
                    numero_factura INTEGER NOT NULL,
                    nit VARCHAR(30) NOT NULL,
                    valor_original NUMERIC(12,2) NOT NULL,
                    valor_abono NUMERIC(12,2) NOT NULL
                        CHECK (valor_abono > 0),
                    valor_con_abono NUMERIC(12,2) NOT NULL,
                    fecha TIMESTAMP DEFAULT CURRENT_TIMESTAMP,

                    FOREIGN KEY (numero_factura)
                        REFERENCES facturas(numero_factura),

                    FOREIGN KEY (nit)
                        REFERENCES clientes(nit)
                );
            """)

            conexion.commit()
            print("Tabla abonos creada correctamente.")

        except Exception as error:
            if conexion:
                conexion.rollback()
            print("Error creando abonos:", error)
            raise

        finally:
            if cursor:
                cursor.close()
            if conexion:
                conexion.close()

    @staticmethod
    def crear_tabla_pagos():
        conexion = None
        cursor = None

        try:
            conexion = ClienteController.obtener_conexion()
            cursor = conexion.cursor()

            cursor.execute("""
                CREATE TABLE IF NOT EXISTS pagos (
                    numero_factura INTEGER NOT NULL,
                    nit VARCHAR(30) NOT NULL,
                    valor_original NUMERIC(12,2) NOT NULL,
                    valor_pago NUMERIC(12,2) NOT NULL
                        CHECK (valor_pago > 0),
                    valor_con_pago NUMERIC(12,2) NOT NULL,
                    fecha TIMESTAMP DEFAULT CURRENT_TIMESTAMP,

                    FOREIGN KEY (numero_factura)
                        REFERENCES facturas(numero_factura),

                    FOREIGN KEY (nit)
                        REFERENCES clientes(nit)
                );
            """)

            conexion.commit()
            print("Tabla pagos creada correctamente.")

        except Exception as error:
            if conexion:
                conexion.rollback()
            print("Error creando pagos:", error)
            raise

        finally:
            if cursor:
                cursor.close()
            if conexion:
                conexion.close()

    # ==========================================
    # ELIMINAR TABLAS
    # ==========================================

    @staticmethod
    def eliminar_tabla_pagos():
        conexion = None
        cursor = None

        try:
            conexion = ClienteController.obtener_conexion()
            cursor = conexion.cursor()

            cursor.execute("DROP TABLE IF EXISTS pagos;")

            conexion.commit()
            print("Tabla pagos eliminada correctamente.")

        except Exception as error:
            if conexion:
                conexion.rollback()
            print("Error eliminando pagos:", error)
            raise

        finally:
            if cursor:
                cursor.close()
            if conexion:
                conexion.close()

    @staticmethod
    def eliminar_tabla_abonos():
        conexion = None
        cursor = None

        try:
            conexion = ClienteController.obtener_conexion()
            cursor = conexion.cursor()

            cursor.execute("DROP TABLE IF EXISTS abonos;")

            conexion.commit()
            print("Tabla abonos eliminada correctamente.")

        except Exception as error:
            if conexion:
                conexion.rollback()
            print("Error eliminando abonos:", error)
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
            print("Error eliminando facturas:", error)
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
            print("Error eliminando clientes:", error)
            raise

        finally:
            if cursor:
                cursor.close()
            if conexion:
                conexion.close()

    # ==========================================
    # CLIENTES
    # ==========================================

    @staticmethod
    def insertar_cliente(cliente):
        conexion = None
        cursor = None

        try:
            conexion = ClienteController.obtener_conexion()
            cursor = conexion.cursor()

            cursor.execute("""
                INSERT INTO clientes (nit, nombre_cliente)
                VALUES (%s, %s);
            """, (cliente.nit, cliente.nombre_cliente))

            conexion.commit()
            print("Cliente insertado correctamente.")

        except Exception as error:
            if conexion:
                conexion.rollback()
            print("Error insertando cliente:", error)
            raise

        finally:
            if cursor:
                cursor.close()
            if conexion:
                conexion.close()

    @staticmethod
    def buscar_cliente(nit):
        conexion = None
        cursor = None

        try:
            conexion = ClienteController.obtener_conexion()
            cursor = conexion.cursor()

            cursor.execute("""
                SELECT nit, nombre_cliente
                FROM clientes
                WHERE nit = %s;
            """, (nit,))

            return cursor.fetchone()

        except Exception as error:
            print("Error buscando cliente:", error)
            raise

        finally:
            if cursor:
                cursor.close()
            if conexion:
                conexion.close()

    @staticmethod
    def eliminar_cliente(nit):
        conexion = None
        cursor = None

        try:
            conexion = ClienteController.obtener_conexion()
            cursor = conexion.cursor()

            cursor.execute("""
                DELETE FROM clientes
                WHERE nit = %s;
            """, (nit,))

            eliminado = cursor.rowcount > 0

            conexion.commit()

            if eliminado:
                print("Cliente eliminado correctamente.")
            else:
                print("No existe un cliente con ese NIT.")

            return eliminado

        except Exception as error:
            if conexion:
                conexion.rollback()
            print("Error eliminando cliente:", error)
            raise

        finally:
            if cursor:
                cursor.close()
            if conexion:
                conexion.close()

    # ==========================================
    # FACTURAS
    # ==========================================

    @staticmethod
    def insertar_factura(factura):
        conexion = None
        cursor = None

        try:
            conexion = ClienteController.obtener_conexion()
            cursor = conexion.cursor()

            subtotal = (
                Decimal(str(factura.numero_servicios))
                * Decimal(str(factura.precio_sensor))
            )

            iva = (subtotal * Decimal("0.19")).quantize(
                Decimal("0.01")
            )

            total = (subtotal + iva).quantize(
                Decimal("0.01")
            )

            print("\n========== DATOS DE LA FACTURA ==========")
            print("NIT:", factura.cliente.nit)
            print("Servicios:", factura.numero_servicios)
            print("Precio sensor:", factura.precio_sensor)
            print("Subtotal:", subtotal)
            print("IVA:", iva)
            print("Total:", total)
            print("=========================================\n")

            valores = {
                "Precio sensor": Decimal(str(factura.precio_sensor)),
                "Subtotal": subtotal,
                "IVA": iva,
                "Total": total
            }

            for nombre, valor in valores.items():
                if not valor.is_finite():
                    raise ValueError(
                        f"El valor de {nombre} no es válido."
                    )

                if abs(valor) >= Decimal("10000000000"):
                    raise ValueError(
                        f"El valor de {nombre} supera el límite "
                        "de NUMERIC(12,2)."
                    )

            cursor.execute("""
                INSERT INTO facturas (
                    nit,
                    numero_servicios,
                    precio_sensor,
                    iva,
                    valor_total
                )
                VALUES (%s, %s, %s, %s, %s)
                RETURNING numero_factura;
            """, (
                factura.cliente.nit,
                factura.numero_servicios,
                factura.precio_sensor,
                iva,
                total
            ))

            numero_factura = cursor.fetchone()[0]

            conexion.commit()

            print("Factura insertada correctamente.")
            print("Número de factura:", numero_factura)

            return numero_factura

        except Exception as error:
            if conexion:
                conexion.rollback()

            print("\n========== ERROR AL INSERTAR FACTURA ==========")
            print("Tipo de error:", type(error).__name__)
            print("Descripción:", error)
            print("================================================\n")

            raise

        finally:
            if cursor:
                cursor.close()
            if conexion:
                conexion.close()

    @staticmethod
    def buscar_factura_por_numero(numero_factura):
        conexion = None
        cursor = None

        try:
            conexion = ClienteController.obtener_conexion()
            cursor = conexion.cursor()

            cursor.execute("""
                SELECT
                    numero_factura,
                    nit,
                    numero_servicios,
                    precio_sensor,
                    iva,
                    valor_total,
                    fecha
                FROM facturas
                WHERE numero_factura = %s;
            """, (numero_factura,))

            return cursor.fetchone()

        except Exception as error:
            print("Error buscando factura:", error)
            raise

        finally:
            if cursor:
                cursor.close()
            if conexion:
                conexion.close()

    @staticmethod
    def listar_facturas_cliente(nit):
        conexion = None
        cursor = None

        try:
            conexion = ClienteController.obtener_conexion()
            cursor = conexion.cursor()

            cursor.execute("""
                SELECT
                    numero_factura,
                    nit,
                    numero_servicios,
                    precio_sensor,
                    iva,
                    valor_total,
                    fecha
                FROM facturas
                WHERE nit = %s
                ORDER BY numero_factura DESC;
            """, (nit,))

            return cursor.fetchall()

        except Exception as error:
            print("Error listando facturas:", error)
            raise

        finally:
            if cursor:
                cursor.close()
            if conexion:
                conexion.close()

    # ==========================================
    # FACTURAS PENDIENTES DE UN CLIENTE
    # ==========================================

    @staticmethod
    def listar_facturas_pendientes(nit):
        conexion = None
        cursor = None

        try:
            conexion = ClienteController.obtener_conexion()
            cursor = conexion.cursor()

            cursor.execute("""
                SELECT
                    numero_factura,
                    nit,
                    numero_servicios,
                    precio_sensor,
                    iva,
                    valor_total,
                    fecha
                FROM facturas
                WHERE nit = %s
                AND valor_total > 0
                ORDER BY fecha DESC;
            """, (nit,))

            return cursor.fetchall()

        except Exception as error:
            print("Error consultando facturas pendientes:", error)
            raise

        finally:
            if cursor:
                cursor.close()
            if conexion:
                conexion.close()

    # ==========================================
    # FACTURAS PAGADAS DE UN CLIENTE
    # ==========================================

    @staticmethod
    def listar_facturas_pagadas(nit):
        conexion = None
        cursor = None

        try:
            conexion = ClienteController.obtener_conexion()
            cursor = conexion.cursor()

            cursor.execute("""
                SELECT
                    numero_factura,
                    nit,
                    numero_servicios,
                    precio_sensor,
                    iva,
                    valor_total,
                    fecha
                FROM facturas
                WHERE nit = %s
                AND valor_total = 0
                ORDER BY fecha DESC;
            """, (nit,))

            return cursor.fetchall()

        except Exception as error:
            print("Error consultando facturas pagadas:", error)
            raise

        finally:
            if cursor:
                cursor.close()
            if conexion:
                conexion.close()

    # ==========================================
    # SUMAR SALDO PENDIENTE DE UN CLIENTE
    # ==========================================

    @staticmethod
    def sumar_facturas_cliente(nit):
        conexion = None
        cursor = None

        try:
            conexion = ClienteController.obtener_conexion()
            cursor = conexion.cursor()

            cursor.execute("""
                SELECT COALESCE(SUM(valor_total), 0)
                FROM facturas
                WHERE nit = %s;
            """, (nit,))

            return cursor.fetchone()[0]

        except Exception as error:
            print("Error sumando facturas:", error)
            raise

        finally:
            if cursor:
                cursor.close()
            if conexion:
                conexion.close()

    # ==========================================
    # REGISTRAR ABONOS
    # ==========================================

    @staticmethod
    def registrar_abono(nit, numero_factura, valor_abono):
        conexion = None
        cursor = None

        try:
            valor_abono = Decimal(str(valor_abono)).quantize(
                Decimal("0.01")
            )

            if not valor_abono.is_finite() or valor_abono <= 0:
                raise ValueError(
                    "El valor del abono debe ser mayor que cero."
                )

            conexion = ClienteController.obtener_conexion()
            cursor = conexion.cursor()

            cursor.execute("""
                SELECT valor_total
                FROM facturas
                WHERE numero_factura = %s
                AND nit = %s
                FOR UPDATE;
            """, (numero_factura, nit))

            factura = cursor.fetchone()

            if factura is None:
                raise ValueError(
                    "No existe una factura con ese número para el NIT indicado."
                )

            valor_original = Decimal(str(factura[0]))

            if valor_original <= 0:
                raise ValueError("Esta factura ya está pagada.")

            if valor_abono > valor_original:
                raise ValueError(
                    "El abono no puede superar el valor pendiente."
                )

            valor_con_abono = (
                valor_original - valor_abono
            ).quantize(Decimal("0.01"))

            cursor.execute("""
                INSERT INTO abonos (
                    numero_factura,
                    nit,
                    valor_original,
                    valor_abono,
                    valor_con_abono
                )
                VALUES (%s, %s, %s, %s, %s);
            """, (
                numero_factura,
                nit,
                valor_original,
                valor_abono,
                valor_con_abono
            ))

            cursor.execute("""
                UPDATE facturas
                SET valor_total = %s
                WHERE numero_factura = %s
                AND nit = %s;
            """, (
                valor_con_abono,
                numero_factura,
                nit
            ))

            conexion.commit()

            print("Abono registrado correctamente.")

            if valor_con_abono == 0:
                print("La factura quedó completamente PAGADA.")
            else:
                print("Saldo pendiente:", valor_con_abono)

            return valor_con_abono

        except Exception as error:
            if conexion:
                conexion.rollback()
            print("Error registrando abono:", error)
            raise

        finally:
            if cursor:
                cursor.close()
            if conexion:
                conexion.close()

    # ==========================================
    # HISTORIAL DE ABONOS
    # ==========================================

    @staticmethod
    def listar_abonos(numero_factura):
        conexion = None
        cursor = None

        try:
            conexion = ClienteController.obtener_conexion()
            cursor = conexion.cursor()

            cursor.execute("""
                SELECT
                    numero_factura,
                    nit,
                    valor_original,
                    valor_abono,
                    valor_con_abono,
                    fecha
                FROM abonos
                WHERE numero_factura = %s
                ORDER BY fecha DESC;
            """, (numero_factura,))

            return cursor.fetchall()

        except Exception as error:
            print("Error consultando abonos:", error)
            raise

        finally:
            if cursor:
                cursor.close()
            if conexion:
                conexion.close()

    # ==========================================
    # REGISTRAR PAGO TOTAL
    # ==========================================

    @staticmethod
    def registrar_pago_total(nit, numero_factura):
        conexion = None
        cursor = None

        try:
            conexion = ClienteController.obtener_conexion()
            cursor = conexion.cursor()

            cursor.execute("""
                SELECT valor_total
                FROM facturas
                WHERE numero_factura = %s
                AND nit = %s
                FOR UPDATE;
            """, (numero_factura, nit))

            factura = cursor.fetchone()

            if factura is None:
                raise ValueError(
                    "No existe una factura con ese número para el NIT indicado."
                )

            valor_original = Decimal(str(factura[0])).quantize(
                Decimal("0.01")
            )

            if valor_original <= 0:
                raise ValueError("Esta factura ya está pagada.")

            valor_pago = valor_original
            valor_con_pago = Decimal("0.00")

            cursor.execute("""
                INSERT INTO pagos (
                    numero_factura,
                    nit,
                    valor_original,
                    valor_pago,
                    valor_con_pago
                )
                VALUES (%s, %s, %s, %s, %s);
            """, (
                numero_factura,
                nit,
                valor_original,
                valor_pago,
                valor_con_pago
            ))

            cursor.execute("""
                UPDATE facturas
                SET valor_total = %s
                WHERE numero_factura = %s
                AND nit = %s;
            """, (
                valor_con_pago,
                numero_factura,
                nit
            ))

            conexion.commit()

            print("====================================")
            print("PAGO TOTAL REGISTRADO CORRECTAMENTE")
            print("NIT:", nit)
            print("Factura:", numero_factura)
            print("Valor pagado:", valor_pago)
            print("Saldo pendiente:", valor_con_pago)
            print("Estado: PAGADA")
            print("====================================")

            return valor_pago

        except Exception as error:
            if conexion:
                conexion.rollback()

            print("Error registrando pago:", error)
            raise

        finally:
            if cursor:
                cursor.close()
            if conexion:
                conexion.close()

    # ==========================================
    # HISTORIAL DE PAGOS
    # ==========================================

    @staticmethod
    def listar_pagos(numero_factura):
        conexion = None
        cursor = None

        try:
            conexion = ClienteController.obtener_conexion()
            cursor = conexion.cursor()

            cursor.execute("""
                SELECT
                    numero_factura,
                    nit,
                    valor_original,
                    valor_pago,
                    valor_con_pago,
                    fecha
                FROM pagos
                WHERE numero_factura = %s
                ORDER BY fecha DESC;
            """, (numero_factura,))

            return cursor.fetchall()

        except Exception as error:
            print("Error consultando pagos:", error)
            raise

        finally:
            if cursor:
                cursor.close()
            if conexion:
                conexion.close()
