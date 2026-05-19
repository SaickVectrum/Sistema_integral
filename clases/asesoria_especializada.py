from clases.servicio import Servicio

class AsesoriaEspecializada(Servicio):

    def __init__(self, nombre, precio_base, horas):

        super().__init__(nombre, precio_base)

        self.horas = horas

    def calcular_costo(self, impuesto=0, descuento=0):

        total = self.precio_base * self.horas

        total += total * impuesto
        total -= total * descuento

        return total

    def descripcion(self):

        return (
            f"Asesoría especializada "
            f"de {self.horas} horas"
        )