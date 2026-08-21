class Usuario:
    def __init__(
        self,
        identificacion: str,
        nombre: str,
        correo: str
    ) -> None:

        identificacion = identificacion.strip()
        nombre = nombre.strip()
        correo = correo.strip()

        if not identificacion:
            raise ValueError("La identificación no puede estar vacía.")

        if not nombre:
            raise ValueError("El nombre no puede estar vacío.")

        if not correo:
            raise ValueError("El correo no puede estar vacío.")

        self.identificacion = identificacion
        self.nombre = nombre
        self.correo = correo

        def mostrar_informacion(self) -> str:
         return (
            f"ID: {self.identificacion} | "
            f"Nombre: {self.nombre} | "
            f"Correo: {self.correo}"
        )

    def __str__(self) -> str:
        return self.mostrar_informacion()