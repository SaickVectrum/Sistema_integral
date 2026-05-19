from clases.servicio import Servicio

class AlquilerEquipo(Servicio):

    def __init__(self, nombre, precio_base, dias):

        super().__init__(nombre, precio_base)

        self.dias = dias

    def calcular_costo(self, descuento=0):

        total = self.precio_base * self.dias
        total -= total * descuento

        return total

    def descripcion(self):

        return (
            f"Alquiler de equipo por "
            f"{self.dias} días"
        )