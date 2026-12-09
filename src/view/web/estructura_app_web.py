
import sys
sys.path.append("src")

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

# Mostrar el formulario principal
@blueprint.route('/')
def inicio():
    return render_template("crear_cliente.html")


# Registrar un cliente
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

        return render_template(
            "crear_cliente.html",
            mensaje=f"Cliente {nombre} guardado correctamente."
        )

    except Exception as error:
        return render_template(
            "crear_cliente.html",
            mensaje=f"Error al guardar el cliente: {error}"
        )


# Mostrar el formulario para buscar clientes
@blueprint.route('/formulario_buscar_cliente')
def formulario_buscar_cliente():
    return render_template("buscar_cliente.html")


# Buscar un cliente por su NIT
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
            cliente=cliente,
            mensaje=None
        )

    except Exception as error:
        return render_template(
            "buscar_cliente.html",
            mensaje=f"Error al buscar el cliente: {error}"
        )


# Eliminar un cliente por su NIT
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

# Crear las tablas de clientes y facturas
@blueprint.route('/crear_tablas', methods=['POST'])
def crear_tablas():

    try:
        ClienteController.crear_tabla_clientes()
        ClienteController.crear_tabla_facturas()

        mensaje = "Tablas de clientes y facturas creadas correctamente."

    except Exception as error:
        mensaje = f"Error al crear las tablas: {error}"

    return render_template(
        "crear_cliente.html",
        mensaje=mensaje
    )


# Eliminar las tablas de facturas y clientes
@blueprint.route('/eliminar_tablas', methods=['POST'])
def eliminar_tablas():

    try:
        ClienteController.eliminar_tabla_facturas()
        ClienteController.eliminar_tabla_clientes()

        mensaje = "Tablas de facturas y clientes eliminadas correctamente."

    except Exception as error:
        mensaje = f"Error al eliminar las tablas: {error}"

    return render_template(
        "crear_cliente.html",
        mensaje=mensaje
    )


# ==========================================
# FUNCIONES DE FACTURAS
# ==========================================

# Calcular el valor de una factura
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

        return (
            f"El valor de la factura de {nombre} "
            f"fue de ${valor_factura}"
        )

    except (ValueError, TypeError):
        return "Error: verifica los valores ingresados.", 400


# Mostrar el formulario para registrar facturas
@blueprint.route('/formulario_factura')
def formulario_factura():
    return render_template("crear_factura.html")


# Registrar una factura
@blueprint.route('/guardar_factura', methods=['POST'])
def guardar_factura():

    try:
        nit = request.form.get("nit", "").strip()
        numero_servicios = int(request.form.get("numero_servicios"))
        precio_sensor = float(request.form.get("precio_sensor"))

        if not nit or numero_servicios <= 0 or precio_sensor <= 0:
            return render_template(
                "crear_factura.html",
                mensaje="Verifica que todos los datos sean válidos."
            )

        # Buscar el cliente mediante su NIT
        cliente = ClienteController.buscar_cliente(nit)

        if cliente is None:
            return render_template(
                "crear_factura.html",
                mensaje="No existe un cliente registrado con ese NIT."
            )

        # Crear el objeto factura
        factura = logica_sensores.Factura(
            cliente,
            numero_servicios,
            precio_sensor
        )

        # Guardar la factura
        ClienteController.insertar_factura(factura)

        mensaje = "Factura registrada correctamente."

    except (ValueError, TypeError):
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

# Mostrar el formulario para buscar facturas
@blueprint.route('/formulario_buscar_facturas')
def formulario_buscar_facturas():
    return render_template("buscar_facturas.html")


# Buscar todas las facturas de un cliente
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
        # Buscar el cliente
        cliente = ClienteController.buscar_cliente(nit)

        if cliente is None:
            return render_template(
                "buscar_facturas.html",
                tipo_consulta="nit",
                cliente=None,
                facturas=[],
                mensaje="No existe un cliente registrado con ese NIT."
            )

        # Buscar las facturas del cliente
        facturas = ClienteController.listar_facturas_cliente(nit)

        return render_template(
            "buscar_facturas.html",
            tipo_consulta="nit",
            cliente=cliente,
            facturas=facturas,
            mensaje=None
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
            mensaje=None if factura else "No se encontró una factura con ese número."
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
        # Buscar el cliente
        cliente = ClienteController.buscar_cliente(nit)

        if cliente is None:
            return render_template(
                "buscar_facturas.html",
                tipo_consulta="total",
                mensaje="No existe un cliente registrado con ese NIT."
            )

        # Calcular el total facturado
        total_facturado = ClienteController.sumar_facturas_cliente(nit)

        print("====================================")
        print("RESULTADO DE LA CONSULTA")
        print("NIT:", cliente.nit)
        print("CLIENTE:", cliente.nombre_cliente)
        print("TOTAL FACTURADO:", total_facturado)
        print("TIPO DE DATO:", type(total_facturado))
        print("====================================")

        # Enviar los datos a la plantilla
        return render_template(
            "buscar_facturas.html",
            tipo_consulta="total",
            cliente_total=cliente,
            total_facturado=total_facturado,
            mensaje=None
        )

    except Exception as error:
        return render_template(
            "buscar_facturas.html",
            tipo_consulta="total",
            mensaje=f"Error al calcular el total facturado: {error}"
        )
