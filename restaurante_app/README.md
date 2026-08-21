# restaurante_app - Semana 10

## Estudiante

Viviana Alexandra Pallo Chiguano

## Descripción

Este proyecto corresponde a la evolución del sistema
restaurante_app desarrollado durante las semanas anteriores.

En esta Semana 10 se incorporó la persistencia de productos
mediante un archivo JSON.

El sistema permite registrar, listar, buscar, actualizar y
eliminar productos. Los productos registrados se almacenan
en el archivo datos/productos.json para que puedan recuperarse
cuando la aplicación vuelva a ejecutarse.

La persistencia se aplica únicamente a los productos.

## Tecnologías utilizadas

- Python
- Programación Orientada a Objetos
- JSON
- Visual Studio Code
- GitHub

## Estructura del proyecto

```text
restaurante_app/
│
├── datos/
│   └── productos.json
│
├── modelos/
│   ├── __init__.py
│   ├── producto.py
│   └── usuario.py
│
├── servicios/
│   ├── __init__.py
│   ├── archivo_servicio.py
│   └── restaurante.py
│
├── main.py
└── README.md