import sys
sys.path.append("src")

from decimal import Decimal, InvalidOperation

from flask import Blueprint, render_template, request

from src.model import logica_sensores
from src.controller.cliente_controller import ClienteController


# ==========================================
# CONFIGURACIÓN DEL BLUEPRINT
# ==========================================

blueprint = Blueprint(
    "vista_clientes",
    __name__,
    template_folder="templates"
)


# ==========================================
# FUNCIÓN GENERAL PARA LOS MENSAJES
# ==========================================

def renderizar(template, **contexto):
    """
    Asigna automáticamente el estado de los mensajes.

    Verde: operaciones exitosas.
    Rojo: errores y advertencias.
    """

    if contexto.get("mensaje") and "estado" not in contexto:
        contexto["estado"] = "error"

    return render_template(template, **contexto)


# ==========================================
# FUNCIONES DE CLIENTES
# ==========================================

@blueprint.route('/')
def inicio():
    return renderizar("crear_cliente.html")


@blueprint.route('/guardar_cliente', methods=['POST'])
def guardar_cliente():

    nit = request.form.get("nit", "").strip()
    nombre = request.form.get("nombre_cliente", "").strip()

    if not nit or not nombre:
        return renderizar(
            "crear_cliente.html",
            mensaje="Debes completar todos los campos."
        )

    try:
        cliente = logica_sensores.Cliente(nit, nombre)
        ClienteController.insertar_cliente(cliente)

        return renderizar(
            "crear_cliente.html",
            mensaje="Cliente guardado correctamente.",
            estado="exito"
        )

    except Exception as error:
        return renderizar(
            "crear_cliente.html",
            mensaje=f"Error al guardar el cliente: {error}",
            estado="error"
        )


@blueprint.route('/formulario_buscar_cliente')
def formulario_buscar_cliente():
    return renderizar("buscar_cliente.html")


@blueprint.route('/buscar_cliente', methods=['GET'])
def buscar_cliente():

    nit = request.args.get("nit", "").strip()

    if not nit:
        return renderizar(
            "buscar_cliente.html",
            mensaje="Debes ingresar un NIT."
        )

    try:
        cliente = ClienteController.buscar_cliente(nit)

        if cliente is None:
            return renderizar(
                "buscar_cliente.html",
                mensaje="No existe un cliente registrado con ese NIT."
            )

        return renderizar(
            "buscar_cliente.html",
            cliente=cliente
        )

    except Exception as error:
        return renderizar(
            "buscar_cliente.html",
            mensaje=f"Error al buscar el cliente: {error}"
        )


# ==========================================
# ELIMINAR CLIENTE
# ==========================================

@blueprint.route('/eliminar_cliente', methods=['POST'])
def eliminar_cliente():

    nit = request.form.get("nit", "").strip()

    if not nit:
        return renderizar(
            "crear_cliente.html",
            mensaje_eliminar="Debes ingresar el NIT del cliente.",
            estado_eliminar="error"
        )

    try:
        eliminado = ClienteController.eliminar_cliente(nit)

        if eliminado:
            return renderizar(
                "crear_cliente.html",
                mensaje_eliminar="Cliente eliminado correctamente.",
                estado_eliminar="exito"
            )

        return renderizar(
            "crear_cliente.html",
            mensaje_eliminar="No existe un cliente con ese NIT.",
            estado_eliminar="error"
        )

    except Exception as error:
        return renderizar(
            "crear_cliente.html",
            mensaje_eliminar=f"Error al eliminar el cliente: {error}",
            estado_eliminar="error"
        )


# ==========================================
# ADMINISTRACIÓN DE TABLAS
# ==========================================

@blueprint.route('/administracion')
def administracion():
    return renderizar("administracion.html")


@blueprint.route('/crear_tablas', methods=['POST'])
def crear_tablas():

    try:
        ClienteController.crear_tabla_clientes()
        ClienteController.crear_tabla_facturas()
        ClienteController.crear_tabla_abonos()
        ClienteController.crear_tabla_pagos()

        mensaje = (
            "Tablas de clientes, facturas, abonos y pagos "
            "creadas correctamente."
        )

        return renderizar(
            "administracion.html",
            mensaje=mensaje,
            estado="exito"
        )

    except Exception as error:
        return renderizar(
            "administracion.html",
            mensaje=f"Error al crear las tablas: {error}",
            estado="error"
        )


@blueprint.route('/eliminar_tablas', methods=['POST'])
def eliminar_tablas():

    try:
        ClienteController.eliminar_tabla_pagos()
        ClienteController.eliminar_tabla_abonos()
        ClienteController.eliminar_tabla_facturas()
        ClienteController.eliminar_tabla_clientes()

        return renderizar(
            "administracion.html",
            mensaje="Tablas eliminadas correctamente.",
            estado="exito"
        )

    except Exception as error:
        return renderizar(
            "administracion.html",
            mensaje=f"Error al eliminar las tablas: {error}",
            estado="error"
        )


# ==========================================
# FUNCIONES DE FACTURAS
# ==========================================

@blueprint.route('/valorfactura')
def calcular_valor_factura():

    try:
        numero_servicios = int(
            request.args.get("numero_servicios")
        )

        precio_sensor = float(
            request.args.get("precio_sensor")
        )

        nombre = request.args.get("nombre_cliente", "")

        valor_factura = logica_sensores.calcular_valor_factura(
            numero_servicios,
            precio_sensor
        )

        return (
            f"El valor de la factura de {nombre} "
            f"fue de {valor_factura}"
        )

    except (ValueError, TypeError):
        return "Error: verifica los valores ingresados.", 400


@blueprint.route('/formulario_factura')
def formulario_factura():
    return renderizar("crear_factura.html")


@blueprint.route('/guardar_factura', methods=['POST'])
def guardar_factura():

    try:
        nit = request.form.get("nit", "").strip()

        numero_servicios = int(
            request.form.get("numero_servicios")
        )

        precio_sensor = Decimal(
            request.form.get("precio_sensor")
        )

        if (
            not nit
            or numero_servicios <= 0
            or not precio_sensor.is_finite()
            or precio_sensor <= 0
        ):
            return renderizar(
                "crear_factura.html",
                mensaje="Verifica que todos los datos sean válidos."
            )

        cliente_encontrado = ClienteController.buscar_cliente(nit)

        if cliente_encontrado is None:
            return renderizar(
                "crear_factura.html",
                mensaje="No existe un cliente registrado con ese NIT."
            )

        cliente = logica_sensores.Cliente(
            cliente_encontrado[0],
            cliente_encontrado[1]
        )

        factura = logica_sensores.Factura(
            cliente,
            numero_servicios,
            precio_sensor
        )

        numero_factura = ClienteController.insertar_factura(factura)

        return renderizar(
            "crear_factura.html",
            mensaje=(
                f"Factura número {numero_factura} "
                "registrada correctamente."
            ),
            estado="exito"
        )

    except (ValueError, TypeError, InvalidOperation):
        return renderizar(
            "crear_factura.html",
            mensaje="Error: verifica los valores numéricos ingresados."
        )

    except Exception as error:
        return renderizar(
            "crear_factura.html",
            mensaje=f"Error al registrar la factura: {error}"
        )


# ==========================================
# BUSCAR FACTURAS POR NIT
# ==========================================

@blueprint.route('/formulario_buscar_facturas')
def formulario_buscar_facturas():
    return renderizar("buscar_facturas.html")


@blueprint.route('/buscar_facturas', methods=['GET'])
def buscar_facturas():

    nit = request.args.get("nit", "").strip()

    if not nit:
        return renderizar(
            "buscar_facturas.html",
            tipo_consulta="nit",
            mensaje="Debes ingresar un NIT."
        )

    try:
        cliente = ClienteController.buscar_cliente(nit)

        if cliente is None:
            return renderizar(
                "buscar_facturas.html",
                tipo_consulta="nit",
                cliente=None,
                facturas=[],
                mensaje="No existe un cliente registrado con ese NIT."
            )

        facturas = ClienteController.listar_facturas_cliente(nit)

        return renderizar(
            "buscar_facturas.html",
            tipo_consulta="nit",
            cliente=cliente,
            facturas=facturas
        )

    except Exception as error:
        return renderizar(
            "buscar_facturas.html",
            tipo_consulta="nit",
            mensaje=f"Error al buscar las facturas: {error}"
        )


# ==========================================
# BUSCAR FACTURA POR NÚMERO
# ==========================================

@blueprint.route('/buscar_factura_numero', methods=['GET'])
def buscar_factura_numero():

    try:
        numero_factura = int(
            request.args.get("numero_factura", "")
        )

        if numero_factura <= 0:
            raise ValueError

        factura = ClienteController.buscar_factura_por_numero(
            numero_factura
        )

        return renderizar(
            "buscar_facturas.html",
            tipo_consulta="numero",
            factura_encontrada=factura,
            mensaje=None if factura else "No se encontró la factura."
        )

    except (ValueError, TypeError):
        return renderizar(
            "buscar_facturas.html",
            tipo_consulta="numero",
            mensaje="Debes ingresar un número de factura válido."
        )

    except Exception as error:
        return renderizar(
            "buscar_facturas.html",
            tipo_consulta="numero",
            mensaje=f"Error al buscar la factura: {error}"
        )


# ==========================================
# SUMAR FACTURAS DE UN CLIENTE
# ==========================================

@blueprint.route('/sumar_facturas_cliente', methods=['GET'])
def sumar_facturas_cliente():

    nit = request.args.get("nit", "").strip()

    if not nit:
        return renderizar(
            "buscar_facturas.html",
            tipo_consulta="total",
            mensaje="Debes ingresar un NIT."
        )

    try:
        cliente = ClienteController.buscar_cliente(nit)

        if cliente is None:
            return renderizar(
                "buscar_facturas.html",
                tipo_consulta="total",
                mensaje="No existe un cliente registrado con ese NIT."
            )

        total_facturado = ClienteController.sumar_facturas_cliente(nit)

        return renderizar(
            "buscar_facturas.html",
            tipo_consulta="total",
            cliente_total=cliente,
            total_facturado=total_facturado
        )

    except Exception as error:
        return renderizar(
            "buscar_facturas.html",
            tipo_consulta="total",
            mensaje=f"Error al calcular el total: {error}"
        )


# ==========================================
# REGISTRAR ABONOS
# ==========================================

@blueprint.route('/formulario_abono')
def formulario_abono():
    return renderizar("crear_abono.html")


@blueprint.route('/guardar_abono', methods=['POST'])
def guardar_abono():

    nit = request.form.get("nit", "").strip()
    numero_factura = request.form.get("numero_factura", "").strip()
    valor_abono = request.form.get("valor_abono", "").strip()

    if not nit or not numero_factura or not valor_abono:
        return renderizar(
            "crear_abono.html",
            mensaje="Debes completar todos los campos."
        )

    try:
        numero_factura = int(numero_factura)
        valor_abono = Decimal(valor_abono)

        if (
            numero_factura <= 0
            or not valor_abono.is_finite()
            or valor_abono <= 0
        ):
            raise ValueError("Los datos ingresados no son válidos.")

        nuevo_valor = ClienteController.registrar_abono(
            nit,
            numero_factura,
            valor_abono
        )

        mensaje = "Abono registrado correctamente."

        if nuevo_valor == 0:
            mensaje += " La factura quedó completamente PAGADA."

        return renderizar(
            "crear_abono.html",
            mensaje=mensaje,
            estado="exito",
            nit=nit,
            numero_factura=numero_factura,
            valor_abono=valor_abono,
            nuevo_valor=nuevo_valor
        )

    except (ValueError, InvalidOperation, TypeError) as error:
        return renderizar(
            "crear_abono.html",
            mensaje=str(error) or "Los datos ingresados no son válidos."
        )

    except Exception as error:
        return renderizar(
            "crear_abono.html",
            mensaje=f"Error al registrar el abono: {error}"
        )


# ==========================================
# FORMULARIO PARA PAGAR UNA FACTURA
# ==========================================

@blueprint.route('/formulario_pagar_factura')
def formulario_pagar_factura():
    return renderizar("pagar_factura.html")


# ==========================================
# PAGAR FACTURA COMPLETAMENTE
# ==========================================

@blueprint.route('/guardar_pago_total', methods=['POST'])
def guardar_pago_total():

    nit = request.form.get("nit", "").strip()
    numero_factura = request.form.get("numero_factura", "").strip()

    if not nit or not numero_factura:
        return renderizar(
            "pagar_factura.html",
            mensaje="Debes ingresar el NIT y el número de factura.",
            nit=nit,
            numero_factura=numero_factura
        )

    try:
        numero_factura = int(numero_factura)

        if numero_factura <= 0:
            raise ValueError

        cliente = ClienteController.buscar_cliente(nit)

        if cliente is None:
            return renderizar(
                "pagar_factura.html",
                mensaje="No existe un cliente registrado con ese NIT.",
                nit=nit,
                numero_factura=numero_factura
            )

        factura = ClienteController.buscar_factura_por_numero(
            numero_factura
        )

        if factura is None or str(factura[1]).strip() != nit:
            return renderizar(
                "pagar_factura.html",
                mensaje="No existe una factura con ese número asociada al NIT ingresado.",
                nit=nit,
                numero_factura=numero_factura
            )

        if Decimal(str(factura[5])) <= 0:
            return renderizar(
                "pagar_factura.html",
                mensaje="Esta factura ya se encuentra completamente pagada.",
                nit=nit,
                numero_factura=numero_factura
            )

        valor_pagado = ClienteController.registrar_pago_total(
            nit,
            numero_factura
        )

        return renderizar(
            "pagar_factura.html",
            mensaje=(
                f"¡Pago registrado correctamente! "
                f"La factura número {numero_factura} quedó completamente pagada. "
                f"Valor pagado: ${Decimal(str(valor_pagado)):,.2f}. "
                "Ahora puedes consultarla en Facturas pagadas."
            ),
            estado="exito",
            nit=nit,
            numero_factura=numero_factura,
            valor_pagado=valor_pagado
        )

    except (ValueError, TypeError):
        return renderizar(
            "pagar_factura.html",
            mensaje="El número de factura ingresado no es válido.",
            nit=nit,
            numero_factura=numero_factura
        )

    except Exception as error:
        return renderizar(
            "pagar_factura.html",
            mensaje=f"Error al pagar la factura: {error}",
            nit=nit,
            numero_factura=numero_factura
        )


# ==========================================
# CONSULTAR FACTURAS PENDIENTES POR NIT
# ==========================================

@blueprint.route('/facturas_pendientes', methods=['GET'])
def facturas_pendientes():

    nit = request.args.get("nit", "").strip()

    if not nit:
        return renderizar(
            "buscar_facturas.html",
            tipo_consulta="pendientes",
            mensaje="Debes ingresar un NIT."
        )

    try:
        cliente = ClienteController.buscar_cliente(nit)

        if cliente is None:
            return renderizar(
                "buscar_facturas.html",
                tipo_consulta="pendientes",
                cliente=None,
                facturas=[],
                mensaje="No existe un cliente registrado con ese NIT."
            )

        facturas = ClienteController.listar_facturas_pendientes(nit)

        return renderizar(
            "buscar_facturas.html",
            tipo_consulta="pendientes",
            cliente=cliente,
            facturas=facturas
        )

    except Exception as error:
        return renderizar(
            "buscar_facturas.html",
            tipo_consulta="pendientes",
            mensaje=f"Error al consultar las facturas pendientes: {error}"
        )


# ==========================================
# CONSULTAR FACTURAS PAGADAS POR NIT
# ==========================================

@blueprint.route('/facturas_pagadas', methods=['GET'])
def facturas_pagadas():

    nit = request.args.get("nit", "").strip()

    if not nit:
        return renderizar(
            "buscar_facturas.html",
            tipo_consulta="pagadas",
            mensaje="Debes ingresar un NIT."
        )

    try:
        cliente = ClienteController.buscar_cliente(nit)

        if cliente is None:
            return renderizar(
                "buscar_facturas.html",
                tipo_consulta="pagadas",
                cliente=None,
                facturas=[],
                mensaje="No existe un cliente registrado con ese NIT."
            )

        facturas = ClienteController.listar_facturas_pagadas(nit)

        return renderizar(
            "buscar_facturas.html",
            tipo_consulta="pagadas",
            cliente=cliente,
            facturas=facturas
        )

    except Exception as error:
        return renderizar(
            "buscar_facturas.html",
            tipo_consulta="pagadas",
            mensaje=f"Error al consultar las facturas pagadas: {error}"
        )


# ==========================================
# CONSULTAR HISTORIAL DE PAGOS
# ==========================================

@blueprint.route('/historial_pagos', methods=['GET'])
def historial_pagos():

    numero_factura = request.args.get("numero_factura", "").strip()

    if not numero_factura:
        return renderizar(
            "buscar_facturas.html",
            tipo_consulta="pagos",
            mensaje="Debes ingresar un número de factura."
        )

    try:
        numero_factura = int(numero_factura)

        if numero_factura <= 0:
            raise ValueError

        factura = ClienteController.buscar_factura_por_numero(
            numero_factura
        )

        if factura is None:
            return renderizar(
                "buscar_facturas.html",
                tipo_consulta="pagos",
                mensaje="No se encontró la factura."
            )

        historial = ClienteController.listar_pagos(
            numero_factura
        )

        return renderizar(
            "buscar_facturas.html",
            tipo_consulta="pagos",
            factura_encontrada=factura,
            historial_pagos=historial
        )

    except (ValueError, TypeError):
        return renderizar(
            "buscar_facturas.html",
            tipo_consulta="pagos",
            mensaje="Debes ingresar un número de factura válido."
        )

    except Exception as error:
        return renderizar(
            "buscar_facturas.html",
            tipo_consulta="pagos",
            mensaje=f"Error al consultar el historial de pagos: {error}"
        )
