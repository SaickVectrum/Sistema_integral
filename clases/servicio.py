from abc import ABC, abstractmethod
from clases.excepciones import ServicioError

class Servicio(ABC):

    def __init__(self, nombre, precio_base):

        self.nombre = nombre
        self.precio_base = precio_base

        self.validar_servicio()

    def validar_servicio(self):

        if self.precio_base <= 0:
            raise ServicioError(
                "El precio base del servicio debe ser mayor a cero"
            )

    @abstractmethod
    def calcular_costo(self):
        pass

    @abstractmethod
    def descripcion(self):
        pass