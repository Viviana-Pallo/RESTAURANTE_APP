from typing import Dict, Any


class Producto:
    def __init__(
        self,
        codigo: str,
        nombre: str,
        categoria: str,
        precio: float
    ) -> None:

        codigo = codigo.strip()
        nombre = nombre.strip()
        categoria = categoria.strip()

        if not codigo:
            raise ValueError("El código no puede estar vacío.")

        if not nombre:
            raise ValueError("El nombre no puede estar vacío.")
        if not categoria:
            raise ValueError("La categoría no puede estar vacía.")

        if precio <= 0:
            raise ValueError("El precio debe ser mayor que cero.")

        self.codigo = codigo
        self.nombre = nombre
        self.categoria = categoria
        self.precio = precio

    def mostrar_informacion(self) -> str:
        return (
            f"Código: {self.codigo} | "
            f"Nombre: {self.nombre} | "
            f"Categoría: {self.categoria} | "
            f"Precio: ${self.precio:.2f}"
        )
    def to_dict(self) -> Dict[str, Any]:
        return {
            "codigo": self.codigo,
            "nombre": self.nombre,
            "categoria": self.categoria,
            "precio": self.precio
        }

    @classmethod
    def from_dict(cls, datos: Dict[str, Any]) -> "Producto":
        try:
            codigo = datos["codigo"]
            nombre = datos["nombre"]
            categoria = datos["categoria"]
            precio = datos["precio"]
        except KeyError as error:
            raise KeyError(
                f"Falta la clave requerida: {error.args[0]}"
            ) from error
        
        try:
            precio = float(precio)
        except (TypeError, ValueError) as error:
            raise ValueError(
                "El precio almacenado no es válido."
            ) from error

        return cls(
            codigo=str(codigo),
            nombre=str(nombre),
            categoria=str(categoria),
            precio=precio
        )

    def __str__(self) -> str:
        return self.mostrar_informacion()