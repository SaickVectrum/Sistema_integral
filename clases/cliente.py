from clases.entidad import Entidad
from clases.excepciones import ClienteError

class Cliente(Entidad):

    def __init__(self, nombre, correo, telefono):

        self.__nombre = nombre
        self.__correo = correo
        self.__telefono = telefono

        self.validar_datos()

    def validar_datos(self):

        try:

            if len(self.__nombre.strip()) < 3:
                raise ClienteError("El nombre debe tener mínimo 3 caracteres")

            if "@" not in self.__correo:
                raise ClienteError("Correo electrónico inválido")

            if not self.__telefono.isdigit():
                raise ClienteError("El teléfono solo debe contener números")

        except Exception as e:

            raise ClienteError("Error validando cliente") from e

    def mostrar_info(self):

        return (
            f"Cliente: {self.__nombre} | "
            f"Correo: {self.__correo} | "
            f"Teléfono: {self.__telefono}"
        )

    def get_nombre(self):
        return self.__nombre