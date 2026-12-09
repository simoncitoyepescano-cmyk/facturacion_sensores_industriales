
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
# FUNCIONES DE CLIENTES
# ==========================================

@blueprint.route('/')
def inicio():
    return render_template("crear_cliente.html")


@blueprint.route('/guardar_cliente', methods=['POST'])
def guardar_cliente():

    nit = request.form.get("nit", "").strip()
    nombre = request.form.get("nombre_cliente", "").strip()

    if not nit or not nombre:
        return render_template(
            "crear_cliente.html",
            mensaje="Debes completar todos los campos."
        )

    try:
        cliente = logica_sensores.Cliente(nit, nombre)

        ClienteController.insertar_cliente(cliente)

        mensaje = "Cliente guardado correctamente."

    except Exception as error:
        mensaje = f"Error al guardar el cliente: {error}"

    return render_template(
        "crear_cliente.html",
        mensaje=mensaje
    )


@blueprint.route('/formulario_buscar_cliente')
def formulario_buscar_cliente():
    return render_template("buscar_cliente.html")


@blueprint.route('/buscar_cliente', methods=['GET'])
def buscar_cliente():

    nit = request.args.get("nit", "").strip()

    if not nit:
        return render_template(
            "buscar_cliente.html",
            mensaje="Debes ingresar un NIT."
        )

    try:
        cliente = ClienteController.buscar_cliente(nit)

        return render_template(
            "buscar_cliente.html",
            cliente=cliente
        )

    except Exception as error:
        return render_template(
            "buscar_cliente.html",
            mensaje=f"Error al buscar el cliente: {error}"
        )


@blueprint.route('/eliminar_cliente', methods=['POST'])
def eliminar_cliente():

    nit = request.form.get("nit", "").strip()

    try:
        eliminado = ClienteController.eliminar_cliente(nit)

        if eliminado:
            mensaje = "Cliente eliminado correctamente."
        else:
            mensaje = "No existe un cliente con ese NIT."

    except Exception as error:
        mensaje = f"Error al eliminar el cliente: {error}"

    return render_template(
        "crear_cliente.html",
        mensaje=mensaje
    )


# ==========================================
# ADMINISTRACIÓN DE TABLAS
# ==========================================

@blueprint.route('/crear_tablas', methods=['POST'])
def crear_tablas():

    try:
        ClienteController.crear_tabla_clientes()
        ClienteController.crear_tabla_facturas()
        ClienteController.crear_tabla_abonos()

        mensaje = "Tablas de clientes, facturas y abonos creadas correctamente."

    except Exception as error:
        mensaje = f"Error al crear las tablas: {error}"

    return render_template(
        "crear_cliente.html",
        mensaje=mensaje
    )


@blueprint.route('/eliminar_tablas', methods=['POST'])
def eliminar_tablas():

    try:
        ClienteController.eliminar_tabla_abonos()
        ClienteController.eliminar_tabla_facturas()
        ClienteController.eliminar_tabla_clientes()

        mensaje = "Tablas eliminadas correctamente."

    except Exception as error:
        mensaje = f"Error al eliminar las tablas: {error}"

    return render_template(
        "crear_cliente.html",
        mensaje=mensaje
    )


# ==========================================
# FUNCIONES DE FACTURAS
# ==========================================

@blueprint.route('/valorfactura')
def calcular_valor_factura():

    try:
        numero_servicios = int(request.args.get("numero_servicios"))
        precio_sensor = float(request.args.get("precio_sensor"))
        nombre = request.args.get("nombre_cliente", "")

        valor_factura = logica_sensores.calcular_valor_factura(
            numero_servicios,
            precio_sensor
        )

        return f"El valor de la factura de {nombre} fue de {valor_factura}"

    except (ValueError, TypeError):
        return "Error: verifica los valores ingresados.", 400


@blueprint.route('/formulario_factura')
def formulario_factura():
    return render_template("crear_factura.html")


@blueprint.route('/guardar_factura', methods=['POST'])
def guardar_factura():

    try:
        nit = request.form.get("nit", "").strip()
        numero_servicios = int(request.form.get("numero_servicios"))
        precio_sensor = Decimal(request.form.get("precio_sensor"))

        if not nit or numero_servicios <= 0 or precio_sensor <= 0:
            return render_template(
                "crear_factura.html",
                mensaje="Verifica que todos los datos sean válidos."
            )

        cliente = ClienteController.buscar_cliente(nit)

        if cliente is None:
            return render_template(
                "crear_factura.html",
                mensaje="No existe un cliente registrado con ese NIT."
            )

        factura = logica_sensores.Factura(
            cliente,
            numero_servicios,
            precio_sensor
        )

        ClienteController.insertar_factura(factura)

        mensaje = "Factura registrada correctamente."

    except (ValueError, TypeError, InvalidOperation):
        mensaje = "Error: verifica los valores numéricos ingresados."

    except Exception as error:
        mensaje = f"Error al registrar la factura: {error}"

    return render_template(
        "crear_factura.html",
        mensaje=mensaje
    )


# ==========================================
# BUSCAR FACTURAS POR NIT
# ==========================================

@blueprint.route('/formulario_buscar_facturas')
def formulario_buscar_facturas():
    return render_template("buscar_facturas.html")


@blueprint.route('/buscar_facturas', methods=['GET'])
def buscar_facturas():

    nit = request.args.get("nit", "").strip()

    if not nit:
        return render_template(
            "buscar_facturas.html",
            tipo_consulta="nit",
            mensaje="Debes ingresar un NIT."
        )

    try:
        cliente = ClienteController.buscar_cliente(nit)

        if cliente is None:
            return render_template(
                "buscar_facturas.html",
                tipo_consulta="nit",
                cliente=None,
                facturas=[],
                mensaje="No existe un cliente registrado con ese NIT."
            )

        facturas = ClienteController.listar_facturas_cliente(nit)

        return render_template(
            "buscar_facturas.html",
            tipo_consulta="nit",
            cliente=cliente,
            facturas=facturas
        )

    except Exception as error:
        return render_template(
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

        return render_template(
            "buscar_facturas.html",
            tipo_consulta="numero",
            factura_encontrada=factura,
            mensaje=None if factura else "No se encontró la factura."
        )

    except (ValueError, TypeError):
        return render_template(
            "buscar_facturas.html",
            tipo_consulta="numero",
            mensaje="Debes ingresar un número de factura válido."
        )

    except Exception as error:
        return render_template(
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
        return render_template(
            "buscar_facturas.html",
            tipo_consulta="total",
            mensaje="Debes ingresar un NIT."
        )

    try:
        cliente = ClienteController.buscar_cliente(nit)

        if cliente is None:
            return render_template(
                "buscar_facturas.html",
                tipo_consulta="total",
                mensaje="No existe un cliente registrado con ese NIT."
            )

        total_facturado = ClienteController.sumar_facturas_cliente(nit)

        return render_template(
            "buscar_facturas.html",
            tipo_consulta="total",
            cliente_total=cliente,
            total_facturado=total_facturado
        )

    except Exception as error:
        return render_template(
            "buscar_facturas.html",
            tipo_consulta="total",
            mensaje=f"Error al calcular el total: {error}"
        )


# ==========================================
# REGISTRAR ABONOS
# ==========================================

@blueprint.route('/formulario_abono')
def formulario_abono():
    return render_template("crear_abono.html")


@blueprint.route('/guardar_abono', methods=['POST'])
def guardar_abono():

    nit = request.form.get("nit", "").strip()
    numero_factura = request.form.get("numero_factura", "").strip()
    valor_abono = request.form.get("valor_abono", "").strip()

    if not nit or not numero_factura or not valor_abono:
        return render_template(
            "crear_abono.html",
            mensaje="Debes completar todos los campos."
        )

    try:
        numero_factura = int(numero_factura)
        valor_abono = Decimal(valor_abono)

        if numero_factura <= 0 or not valor_abono.is_finite():
            raise ValueError

        nuevo_valor = ClienteController.registrar_abono(
            nit,
            numero_factura,
            valor_abono
        )

        return render_template(
            "crear_abono.html",
            mensaje="Abono registrado correctamente.",
            nit=nit,
            numero_factura=numero_factura,
            valor_abono=valor_abono,
            nuevo_valor=nuevo_valor
        )

    except (ValueError, InvalidOperation, TypeError) as error:
        return render_template(
            "crear_abono.html",
            mensaje=str(error) or "Los datos ingresados no son válidos."
        )

    except Exception as error:
        return render_template(
            "crear_abono.html",
            mensaje=f"Error al registrar el abono: {error}"
        )
