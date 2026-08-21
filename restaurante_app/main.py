from pathlib import Path
from typing import Optional

from modelos.producto import Producto
from modelos.usuario import Usuario
from servicios.archivo_servicio import ArchivoServicio
from servicios.restaurante import Restaurante


# ==========================================
# CONFIGURACIÓN
# ==========================================

RUTA_PRODUCTOS = (
    Path(__file__).resolve().parent
    / "datos"
    / "productos.json"
)


# ==========================================
# MENÚ
# ==========================================

def mostrar_menu() -> None:
    print("\n" + "=" * 50)
    print("       SISTEMA DE GESTIÓN - RESTAURANTE")
    print("=" * 50)
    print("1. Registrar producto")
    print("2. Listar productos")
    print("3. Buscar producto")
    print("4. Actualizar producto")
    print("5. Eliminar producto")
    print("6. Registrar usuario")
    print("7. Listar usuarios")
    print("0. Salir")
    print("=" * 50)


# ==========================================
# FUNCIONES AUXILIARES
# ==========================================

def leer_precio() -> Optional[float]:
    try:
        precio = float(
            input("Ingrese el precio del producto: ")
        )

        if precio <= 0:
            print(
                "Error: el precio debe ser mayor que cero."
            )
            return None

        return precio

    except ValueError:
        print(
            "Error: debe ingresar un número válido."
        )
        return None


def mostrar_producto(producto: Producto) -> None:
    print("-" * 60)
    print(producto.mostrar_informacion())
    print("-" * 60)


# ==========================================
# PRODUCTOS
# ==========================================

def registrar_producto(
    restaurante: Restaurante,
    archivo_servicio: ArchivoServicio
) -> None:

    print("\n--- REGISTRAR PRODUCTO ---")

    codigo = input(
        "Ingrese código del producto: "
    ).strip()

    nombre = input(
        "Ingrese nombre del producto: "
    ).strip()

    categoria = input(
        "Ingrese categoría del producto: "
    ).strip()

    precio = leer_precio()

    if precio is None:
        return

    try:
        producto = Producto(
            codigo=codigo,
            nombre=nombre,
            categoria=categoria,
            precio=precio
        )

        registrado = restaurante.registrar_producto(
            producto
        )

        if not registrado:
            print(
                "Error: ya existe un producto "
                "con ese código."
            )
            return

        if archivo_servicio.guardar_productos(
            restaurante.listar_productos()
        ):
            print(
                "Producto registrado y guardado "
                "correctamente."
            )
        else:
            print(
                "El producto fue registrado en memoria, "
                "pero no pudo guardarse en el archivo."
            )

    except ValueError as error:
        print(f"Error: {error}")


def listar_productos(
    restaurante: Restaurante
) -> None:

    print("\n--- LISTA DE PRODUCTOS ---")

    productos = restaurante.listar_productos()

    if not productos:
        print("No existen productos registrados.")
        return

    for producto in productos:
        mostrar_producto(producto)


def buscar_producto(
    restaurante: Restaurante
) -> None:

    print("\n--- BUSCAR PRODUCTO ---")

    codigo = input(
        "Ingrese el código del producto: "
    ).strip()

    producto = restaurante.buscar_producto(codigo)

    if producto is None:
        print("Producto no encontrado.")
        return

    print("Producto encontrado:")
    mostrar_producto(producto)


def actualizar_producto(
    restaurante: Restaurante,
    archivo_servicio: ArchivoServicio
) -> None:

    print("\n--- ACTUALIZAR PRODUCTO ---")

    codigo = input(
        "Ingrese el código del producto a actualizar: "
    ).strip()

    producto = restaurante.buscar_producto(codigo)

    if producto is None:
        print("Producto no encontrado.")
        return

    print("\nDatos actuales:")
    mostrar_producto(producto)

    nombre = input(
        "Ingrese el nuevo nombre: "
    ).strip()

    categoria = input(
        "Ingrese la nueva categoría: "
    ).strip()

    precio = leer_precio()

    if precio is None:
        return

    try:
        actualizado = restaurante.actualizar_producto(
            codigo=codigo,
            nombre=nombre,
            categoria=categoria,
            precio=precio
        )

        if not actualizado:
            print("No fue posible actualizar el producto.")
            return

        if archivo_servicio.guardar_productos(
            restaurante.listar_productos()
        ):
            print(
                "Producto actualizado y guardado "
                "correctamente."
            )
        else:
            print(
                "El producto fue actualizado en memoria, "
                "pero no pudo guardarse en el archivo."
            )

    except ValueError as error:
        print(f"Error: {error}")


def eliminar_producto(
    restaurante: Restaurante,
    archivo_servicio: ArchivoServicio
) -> None:

    print("\n--- ELIMINAR PRODUCTO ---")

    codigo = input(
        "Ingrese el código del producto a eliminar: "
    ).strip()

    producto = restaurante.buscar_producto(codigo)

    if producto is None:
        print("Producto no encontrado.")
        return

    print("\nProducto seleccionado:")
    mostrar_producto(producto)

    confirmacion = input(
        "¿Está seguro de eliminarlo? (s/n): "
    ).strip().lower()

    if confirmacion != "s":
        print("Operación cancelada.")
        return

    eliminado = restaurante.eliminar_producto(codigo)

    if not eliminado:
        print("No fue posible eliminar el producto.")
        return

    if archivo_servicio.guardar_productos(
        restaurante.listar_productos()
    ):
        print(
            "Producto eliminado y archivo actualizado "
            "correctamente."
        )
    else:
        print(
            "El producto fue eliminado en memoria, "
            "pero no pudo actualizarse el archivo."
        )


# ==========================================
# USUARIOS
# ==========================================

def registrar_usuario(
    restaurante: Restaurante
) -> None:

    print("\n--- REGISTRAR USUARIO ---")

    identificacion = input(
        "Ingrese identificación: "
    ).strip()

    nombre = input(
        "Ingrese nombre: "
    ).strip()

    correo = input(
        "Ingrese correo: "
    ).strip()

    try:
        usuario = Usuario(
            identificacion=identificacion,
            nombre=nombre,
            correo=correo
        )

        registrado = restaurante.registrar_usuario(
            usuario
        )

        if registrado:
            print(
                "Usuario registrado correctamente."
            )
        else:
            print(
                "Error: ya existe un usuario "
                "con esa identificación."
            )

    except ValueError as error:
        print(f"Error: {error}")


def listar_usuarios(
    restaurante: Restaurante
) -> None:

    print("\n--- LISTA DE USUARIOS ---")

    usuarios = restaurante.listar_usuarios()

    if not usuarios:
        print("No existen usuarios registrados.")
        return

    for usuario in usuarios:
        print("-" * 60)
        print(usuario.mostrar_informacion())
        print("-" * 60)


# ==========================================
# CARGA INICIAL
# ==========================================

def cargar_productos_iniciales(
    restaurante: Restaurante,
    archivo_servicio: ArchivoServicio
) -> None:

    productos = archivo_servicio.cargar_productos()

    for producto in productos:
        if restaurante.buscar_producto(
            producto.codigo
        ) is None:

            restaurante.registrar_producto(producto)

    if productos:
        print(
            f"\nSe cargaron {len(productos)} "
            f"producto(s) desde productos.json."
        )
    else:
        print(
            "\nNo existen productos almacenados."
        )


# ==========================================
# PROGRAMA PRINCIPAL
# ==========================================

def ejecutar_programa() -> None:

    restaurante = Restaurante()

    archivo_servicio = ArchivoServicio(
        str(RUTA_PRODUCTOS)
    )

    cargar_productos_iniciales(
        restaurante,
        archivo_servicio
    )

    while True:

        mostrar_menu()

        opcion = input(
            "Seleccione una opción: "
        ).strip()

        if opcion == "1":
            registrar_producto(
                restaurante,
                archivo_servicio
            )

        elif opcion == "2":
            listar_productos(restaurante)

        elif opcion == "3":
            buscar_producto(restaurante)

        elif opcion == "4":
            actualizar_producto(
                restaurante,
                archivo_servicio
            )

        elif opcion == "5":
            eliminar_producto(
                restaurante,
                archivo_servicio
            )

        elif opcion == "6":
            registrar_usuario(restaurante)

        elif opcion == "7":
            listar_usuarios(restaurante)

        elif opcion == "0":
            print(
                "\nGracias por utilizar "
                "el sistema del restaurante."
            )
            break

        else:
            print(
                "\nOpción inválida. "
                "Seleccione una opción del menú."
            )


if __name__ == "__main__":
    ejecutar_programa()