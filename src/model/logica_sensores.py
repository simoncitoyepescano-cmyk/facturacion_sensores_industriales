class Cliente:
    """
    Clase que representa a un cliente
    "nit": Identificador del cliente.
    "cliente": Es una cadena de texto que contiene el nombre o identificador
    del cliente.
    """
    def __init__(self,nit:str,nombre_cliente: str):
        self.nit = nit
        self.nombre_cliente = nombre_cliente

    def is_equal(self, otro) -> bool:
        """ Verifica cada atributo de self contra otra
        instancia de esta clase y dispara una excepción si no
        son iguales"""

        assert (self.nit == otro.nit)
        assert (self.nombre_cliente == otro.nombre_cliente)
        return True


class Factura:
    def __init__(self, cliente: Cliente, numero_servicios: int, precio_sensor: float, numero_factura=None, iva=None, valor_total=None, fecha=None):
        self.cliente = cliente
        self.numero_servicios = numero_servicios
        self.precio_sensor = precio_sensor
        self.numero_factura = numero_factura
        self.iva = iva
        self.valor_total = valor_total
        self.fecha = fecha

    def detalles_compra(self):
        return f"""Número de factura: {self.numero_factura} NIT: {self.cliente.nit} Cliente: {self.cliente.nombre_cliente} Sensores activos: {self.numero_servicios} Precio por sensor: {self.precio_sensor} IVA: {self.iva} Valor total: {self.valor_total} Fecha: {self.fecha} """


class ServiciosInvalidos(Exception):
    def __init__(self):
        super().__init__(
            "CALCULAR: Valor Factura. No es posible calcular la factura. "
            "Ingrese un valor de numero de servicios mayor que cero."
        )

class PrecioInvalido(Exception):
    def __init__(self):
        super().__init__(
            "CALCULAR: Valor Factura. No es posible calcular la factura. "
            "Ingrese un precio unitario de servicios mayor que cero."
        )

def verificar_numero_servicios(numero_servicios):
    if numero_servicios <= 0:
        raise ServiciosInvalidos()

def verificar_precio_sensor(precio_sensor):
    if precio_sensor <= 0:
        raise PrecioInvalido()

def verificar_precio_unitario(precio_unitario):
    if precio_unitario <= 0:
        raise PrecioInvalido()

def calcular_valor_factura(numero_servicios: int, precio_unitario: float) -> float:
    """Devuelve un float que contiene el valor de servicios que debera pagar cada Cliente
    según su "numero de servicios" y el "precio unitario" de cada sensor multiplicandolo por
    un valor fijo del iva que seria el 19%.
    "numero_servicios": Es un entero que contiene el número de servicios que estan siendo
    utilizados actualmente por la empresa.
    "precio_sensor": Es un flotante que contiene el precio unitario de cada sensor
    que podria variar según el cliente."""

    verificar_numero_servicios(numero_servicios)
    verificar_precio_unitario(precio_unitario)

    porcentaje_iva = 19 / 100  #VALOR FIJO PUESTO POR LA EMPRESA
    iva = porcentaje_iva * (numero_servicios * precio_unitario)
    valor_servicios = (numero_servicios * precio_unitario) + iva

    return valor_servicios

