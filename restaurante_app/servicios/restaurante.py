from typing import List, Optional

from modelos.producto import Producto
from modelos.usuario import Usuario


class Restaurante:
    def __init__(self) -> None:
        self.productos: List[Producto] = []
        self.usuarios: List[Usuario] = []

    # ==========================
    # PRODUCTOS
    # ==========================

    def registrar_producto(self, producto: Producto) -> bool:
        if self.buscar_producto(producto.codigo) is not None:
            return False

        self.productos.append(producto)
        return True
    def listar_productos(self) -> List[Producto]:
        return self.productos.copy()

    def buscar_producto(self, codigo: str) -> Optional[Producto]:
        codigo = codigo.strip()

        for producto in self.productos:
            if producto.codigo == codigo:
                return producto

        return None

    def actualizar_producto(
        self,
        codigo: str,
        nombre: str,
        categoria: str,
        precio: float
    ) -> bool:

        producto = self.buscar_producto(codigo)

        if producto is None:
            return False
        producto.nombre = nombre.strip()
        producto.categoria = categoria.strip()

        if not producto.nombre:
            raise ValueError("El nombre no puede estar vacío.")

        if not producto.categoria:
            raise ValueError("La categoría no puede estar vacía.")

        if precio <= 0:
            raise ValueError("El precio debe ser mayor que cero.")

        producto.precio = precio

        return True

    def eliminar_producto(self, codigo: str) -> bool:
        producto = self.buscar_producto(codigo)

        if producto is None:
            return False

        self.productos.remove(producto)
        return True
    def establecer_productos(
        self,
        productos: List[Producto]
    ) -> None:

        self.productos = productos

    # ==========================
    # USUARIOS
    # ==========================

    def registrar_usuario(self, usuario: Usuario) -> bool:
        for usuario_existente in self.usuarios:
            if usuario_existente.identificacion == usuario.identificacion:
                return False

        self.usuarios.append(usuario)
        return True

    def listar_usuarios(self) -> List[Usuario]:
        return self.usuarios.copy()
    
    def buscar_usuario(
        self,
        identificacion: str
    ) -> Optional[Usuario]:

        identificacion = identificacion.strip()

        for usuario in self.usuarios:
            if usuario.identificacion == identificacion:
                return usuario

        return None

    