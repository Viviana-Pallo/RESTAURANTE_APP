import json
from typing import List

from modelos.producto import Producto


class ArchivoServicio:
    def __init__(self, ruta_archivo: str) -> None:
        self.ruta_archivo = ruta_archivo

    def guardar_productos(
        self,
        productos: List[Producto]
    ) -> bool:

        datos = []

        for producto in productos:
            datos.append(producto.to_dict())
        try:
            with open(
                self.ruta_archivo,
                "w",
                encoding="utf-8"
            ) as archivo:

                json.dump(
                    datos,
                    archivo,
                    ensure_ascii=False,
                    indent=4
                )

            return True

        except PermissionError:
            print(
                "Error: no existen permisos suficientes "
                "para escribir el archivo."
            )
            return False
    def cargar_productos(self) -> List[Producto]:
        try:
            with open(
                self.ruta_archivo,
                "r",
                encoding="utf-8"
            ) as archivo:

                datos = json.load(archivo)

        except FileNotFoundError:
            print(
                "Aviso: el archivo productos.json no existe."
            )
            print(
                "El sistema iniciará con una colección vacía."
            )
            return []

        except json.JSONDecodeError:
            print(
                "Error: productos.json no contiene "
                "un JSON válido."
            )
            return []

        except PermissionError:
            print(
                "Error: no existen permisos suficientes "
                "para leer el archivo."
            )
            return []

        if not isinstance(datos, list):
            print(
                "Error: la estructura del archivo JSON "
                "debe ser una lista."
            )
            return []

        productos = []

        for numero, registro in enumerate(datos, start=1):

            if not isinstance(registro, dict):
                print(
                    f"Aviso: el registro {numero} "
                    f"no es un objeto válido."
                )
                continue

            try:
                producto = Producto.from_dict(registro)
                productos.append(producto)

            except KeyError as error:
                print(
                    f"Aviso: el registro {numero} "
                    f"no contiene la clave {error.args[0]}."
                )

            except ValueError as error:
                print(
                    f"Aviso: el registro {numero} "
                    f"contiene datos inválidos: {error}"
                )

        return productos