 
<div align="center">

# 🔴 ARSA TECHNOLOGY

### SISTEMA DE FACTURACIÓN DE SENSORES INDUSTRIALES

**Gestión de clientes · Facturación · Abonos · Pagos**

<img src="static/img/logo-arsa.webp.jpeg" alt="ARSA Technology" width="260">

![Python](https://img.shields.io/badge/Python-3.x-171719?style=for-the-badge&logo=python&logoColor=white)
![Flask](https://img.shields.io/badge/Flask-Web%20Framework-b51222?style=for-the-badge&logo=flask&logoColor=white)
![PostgreSQL](https://img.shields.io/badge/PostgreSQL-Database-171719?style=for-the-badge&logo=postgresql&logoColor=white)
![Status](https://img.shields.io/badge/Estado-En%20desarrollo-b51222?style=for-the-badge)

---

*Solución web para la administración y el control de operaciones de facturación de sensores industriales.*

</div>

## 🔴 1. Descripción del proyecto

**ARSA TECHNOLOGY** es un sistema web de facturación desarrollado para facilitar la administración de clientes, la generación de facturas y el seguimiento de los pagos relacionados con la comercialización de sensores industriales.

La aplicación permite centralizar la información y llevar un control organizado de las operaciones comerciales, desde el registro de un cliente hasta el pago completo de sus facturas.

El sistema utiliza **Python y Flask** para gestionar la lógica de la aplicación, junto con **PostgreSQL** como sistema de almacenamiento de información.

## ⚙️ 2. Funcionalidades principales

| Módulo | Descripción |
|---|---|
| 👤 Registro de clientes | Permite registrar nuevos clientes mediante su NIT y nombre. |
| 🔍 Búsqueda de clientes | Facilita la consulta de la información de los clientes registrados. |
| 📄 Registro de facturas | Permite generar facturas a partir de los servicios y precios de los sensores. |
| 📋 Consulta de facturas | Permite consultar facturas por cliente, número de factura y estado. |
| 💳 Registro de abonos | Registra pagos parciales y actualiza el saldo pendiente de una factura. |
| 💰 Pago total | Permite cancelar el saldo pendiente de una factura. |
| ⚙️ Administración | Incluye herramientas para gestionar la estructura de las tablas de la base de datos. |

### Control de pagos

El sistema diferencia las facturas según su saldo pendiente:

- **Factura pendiente:** conserva un valor pendiente de pago.
- **Factura pagada:** tiene un saldo pendiente igual a cero.
- **Abonos:** permiten registrar pagos parciales sin perder el historial.
- **Pagos totales:** registran la cancelación completa de una factura.

## 🧮 3. Cálculo de facturación

El sistema contempla el cálculo del impuesto al valor agregado (IVA) del 19 %.

La estructura general del cálculo es:

| Concepto | Operación |
|---|---|
| Subtotal | Número de servicios × Precio del sensor |
| IVA | Subtotal × 0.19 |
| Total | Subtotal + IVA |

**Ejemplo ilustrativo:**

- Subtotal: $100.000
- IVA (19 %): $19.000
- Total: $119.000

Los valores se calculan automáticamente a partir de los datos registrados.

## 🛠️ 4. Tecnologías utilizadas

| Tecnología | Aplicación |
|---|---|
| Python | Lenguaje principal de programación. |
| Flask | Desarrollo del servidor y las rutas web. |
| PostgreSQL | Gestión y almacenamiento de datos. |
| Psycopg2 | Conexión entre Python y PostgreSQL. |
| HTML5 | Estructura de las páginas web. |
| CSS3 | Diseño visual y adaptación de la interfaz. |
| Jinja2 | Renderizado dinámico de plantillas. |
| Git y GitHub | Control de versiones y alojamiento del código. |
| Render | Servicio utilizado para alojar la base de datos PostgreSQL. |

## 🏗️ 5. Arquitectura del proyecto

El proyecto organiza sus componentes siguiendo una separación de responsabilidades inspirada en el patrón **Modelo - Vista - Controlador (MVC)**.

- **Modelo:** gestiona la conexión y las operaciones relacionadas con los datos.
- **Vista:** contiene las páginas y elementos visuales de la aplicación.
- **Controlador:** procesa las solicitudes y coordina las operaciones del sistema.

### Organización general

```text
facturacion_sensores_industriales/
│
├── app_web.py
│
├── SecretConfig.py
│
├── src/
│   ├── controller/
│   │   └── cliente_controller.py
│   │
│   ├── model/
│   │   └── logica_sensores.py
│   │
│   └── view/
│       └── web/
│           └── estructura_app_web.py
│
├── templates/
│   ├── crear_cliente.html
│   ├── buscar_cliente.html
│   ├── crear_factura.html
│   ├── buscar_facturas.html
│   ├── crear_abono.html
│   ├── pagar_factura.html
│   └── administracion.html
│
├── static/
│   ├── css/
│   │   └── estilos.css
│   │
│   └── img/
│       └── logo-arsa.webp.jpeg
│
└── README.md
```

*La estructura representa los componentes principales del proyecto. Pueden existir otros archivos auxiliares y configuraciones.*

## 🚀 6. Instalación y ejecución

### Requisitos previos

Antes de ejecutar el proyecto, debes contar con:

- Python instalado.
- PostgreSQL configurado y disponible.
- Git instalado.
- Un editor de código, como Visual Studio Code.

### Paso 1. Clonar el repositorio

```bash
git clone https://github.com/simoncitoyepescano-cmyk/facturacion_sensores_industriales.git
```

Ingresar a la carpeta:

```bash
cd facturacion_sensores_industriales
```

### Paso 2. Crear un entorno virtual

```bash
python -m venv venv
```

Activarlo en Windows:

```bash
venv\Scripts\activate
```

### Paso 3. Instalar las dependencias

```bash
python -m pip install Flask psycopg2-binary
```

### Paso 4. Configurar la conexión a la base de datos

El proyecto utiliza el archivo `SecretConfig.py` para gestionar los parámetros de conexión con PostgreSQL.

La configuración debe contener los datos correspondientes a:

- Nombre de la base de datos.
- Usuario.
- Contraseña.
- Host.
- Puerto.

**Importante:** las credenciales son información privada. No deben publicarse en repositorios públicos ni compartirse con terceros.

### Paso 5. Ejecutar la aplicación

Desde la carpeta principal del proyecto:

```bash
python app_web.py
```

Si el servidor inicia correctamente, abre la dirección local que indique Flask en la terminal, normalmente:

```text
http://127.0.0.1:5000/
```

## 🗄️ 7. Base de datos

El sistema utiliza PostgreSQL para almacenar y consultar la información.

Las principales entidades de información son:

| Tabla | Información almacenada |
|---|---|
| clientes | Datos de identificación de los clientes. |
| facturas | Información y valores de las facturas. |
| abonos | Historial de pagos parciales. |
| pagos | Registro de pagos totales. |

La creación de las tablas se encuentra disponible desde el módulo de administración.

**Recomendación:** antes de realizar cualquier operación administrativa sobre la estructura de la base de datos, se deben realizar copias de seguridad.

La opción de eliminación de tablas es destructiva y puede ocasionar la pérdida de información.

## 🎨 8. Identidad visual

La interfaz de ARSA TECHNOLOGY utiliza una identidad visual empresarial inspirada en el sector industrial.

| Color | Código | Aplicación |
|---|---|---|
| 🔴 Rojo ARSA | `#B51222` | Botones, acciones principales y elementos destacados. |
| ⚫ Negro | `#171719` | Barra lateral y elementos de identidad. |
| ◼ Grafito | `#222326` | Superficies oscuras y elementos de navegación. |
| ⚪ Blanco | `#FFFFFF` | Tarjetas, formularios y espacios de contenido. |
| Gris claro | `#F3F4F6` | Fondos y elementos secundarios. |

El diseño busca ofrecer una experiencia de uso clara, organizada, consistente y adaptable a diferentes tamaños de pantalla.

## 🔐 9. Consideraciones de seguridad

- Proteger las credenciales de acceso a PostgreSQL.
- Evitar publicar archivos de configuración con contraseñas.
- Realizar copias de seguridad periódicas.
- Verificar los datos antes de registrar facturas y pagos.
- Evitar ejecutar operaciones destructivas sin autorización.
- Mantener un control adecuado de los registros comerciales.

## 👨‍💻 10. Autores

**Proyecto:** Sistema de Facturación de Sensores Industriales

**Organización:** ARSA TECHNOLOGY

**Repositorio:** [facturacion_sensores_industriales](https://github.com/simoncitoyepescano-cmyk/facturacion_sensores_industriales)

---

<div align="center">

### ARSA TECHNOLOGY

**Tecnología para una gestión más organizada y eficiente.**

*Sistema de Facturación de Sensores Industriales*

🔴 **INNOVACIÓN · CONTROL · GESTIÓN**

</div>
