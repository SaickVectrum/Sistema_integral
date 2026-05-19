from clases.servicio import Servicio

class ReservaSala(Servicio):

    def __init__(self, nombre, precio_base, horas):

        super().__init__(nombre, precio_base)

        self.horas = horas

    def calcular_costo(self, impuesto=0):

        total = self.precio_base * self.horas
        total += total * impuesto

        return total

    def descripcion(self):

        return (
            f"Reserva de sala por "
            f"{self.horas} horas"
        )