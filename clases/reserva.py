from clases.excepciones import ReservaError
from clases.logger import registrar_log

class Reserva:

    def __init__(self, cliente, servicio, duracion):

        self.cliente = cliente
        self.servicio = servicio
        self.duracion = duracion
        self.estado = "Pendiente"

    def confirmar(self):

        try:

            if self.cliente is None:
                raise ReservaError(
                    "La reserva debe tener un cliente"
                )

            if self.duracion <= 0:
                raise ReservaError(
                    "La duración debe ser mayor a cero"
                )

            self.estado = "Confirmada"

            registrar_log(
                f"Reserva confirmada para "
                f"{self.cliente.get_nombre()}"
            )

            print("Reserva confirmada")

        except ReservaError as e:

            registrar_log(f"ERROR RESERVA: {e}")

            print(f"Error: {e}")

        else:

            print("Proceso realizado correctamente")

        finally:

            print("Finalizó el proceso de reserva\n")

    def cancelar(self):

        try:

            self.estado = "Cancelada"

            registrar_log(
                f"Reserva cancelada para "
                f"{self.cliente.get_nombre()}"
            )

            print("Reserva cancelada")

        except Exception as e:

            registrar_log(f"ERROR CANCELACIÓN: {e}")

    def mostrar_reserva(self):

        return (
            f"\nCliente: {self.cliente.get_nombre()}"
            f"\nServicio: {self.servicio.nombre}"
            f"\nEstado: {self.estado}"
        )