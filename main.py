from clases.cliente import Cliente
from clases.reserva_sala import ReservaSala
from clases.alquiler_equipo import AlquilerEquipo
from clases.asesoria_especializada import AsesoriaEspecializada
from clases.reserva import Reserva
from clases.logger import registrar_log


clientes = []
reservas = []
servicios = []


def simulacion():
    # 1 CLIENTE VÁLIDO
    try:

        cliente1 = Cliente(
            "Victor Zea",
            "victor@gmail.com",
            "3001234567"
        )

        clientes.append(cliente1)

        print("Cliente registrado correctamente")

    except Exception as e:

        registrar_log(f"ERROR CLIENTE: {e}")


    # 2 CLIENTE INVÁLIDO
    try:

        cliente2 = Cliente(
            "aa",
            "correo_malo",
            "telefono"
        )

        clientes.append(cliente2)

    except Exception as e:

        registrar_log(f"ERROR CLIENTE: {e}")

        print("Error registrando cliente inválido")


    # 3 SERVICIO VÁLIDO
    try:

        sala = ReservaSala(
            "Sala Premium",
            50000,
            3
        )

        servicios.append(sala)

        print("Servicio sala creado")

    except Exception as e:

        registrar_log(f"ERROR SERVICIO: {e}")


    # 4 SERVICIO INVÁLIDO
    try:

        servicio_malo = AlquilerEquipo(
            "Computador Gamer",
            -5000,
            5
        )

        servicios.append(servicio_malo)

    except Exception as e:

        registrar_log(f"ERROR SERVICIO: {e}")

        print("Error creando servicio inválido")


    # 5 ASESORÍA VÁLIDA
    try:

        asesoria = AsesoriaEspecializada(
            "Asesoría Python",
            100000,
            2
        )

        servicios.append(asesoria)

        print("Asesoría creada correctamente")

    except Exception as e:

        registrar_log(f"ERROR ASESORÍA: {e}")


    # 6 RESERVA EXITOSA
    try:

        reserva1 = Reserva(
            cliente1,
            sala,
            3
        )

        reserva1.confirmar()

        reservas.append(reserva1)

    except Exception as e:

        registrar_log(f"ERROR RESERVA: {e}")


    # 7 RESERVA INVÁLIDA
    try:

        reserva2 = Reserva(
            cliente1,
            sala,
            -5
        )

        reserva2.confirmar()

    except Exception as e:

        registrar_log(f"ERROR RESERVA: {e}")


    # 8 RESERVA SIN CLIENTE
    try:

        reserva3 = Reserva(
            None,
            asesoria,
            2
        )

        reserva3.confirmar()

    except Exception as e:

        registrar_log(f"ERROR RESERVA: {e}")


    # 9 CANCELACIÓN
    try:

        reserva1.cancelar()

    except Exception as e:

        registrar_log(f"ERROR CANCELACIÓN: {e}")


    # 10 CÁLCULO DE COSTO
    try:

        costo = asesoria.calcular_costo(
            impuesto=0.19,
            descuento=0.10
        )

        print(f"Costo calculado: ${costo}")

    except Exception as e:

        registrar_log(f"ERROR COSTO: {e}")


    print("\n========== RESERVAS ==========")

    for reserva in reservas:

        print(reserva.mostrar_reserva())


def menu():

    while True:

        print("\n========= MENÚ =========")

        print("1. Ver clientes")
        print("2. Ver servicios")
        print("3. Ver reservas")
        print("4. Salir")

        opcion = input("Seleccione una opción: ")

        try:

            if opcion == "1":

                print("\n--- CLIENTES ---")

                for cliente in clientes:

                    print(cliente.mostrar_info())

            elif opcion == "2":

                print("\n--- SERVICIOS ---")

                for servicio in servicios:

                    print(servicio.descripcion())

            elif opcion == "3":

                print("\n--- RESERVAS ---")

                for reserva in reservas:

                    print(reserva.mostrar_reserva())

            elif opcion == "4":

                print("Saliendo del sistema...")
                break

            else:

                raise ValueError("Opción inválida")

        except ValueError as e:

            registrar_log(f"ERROR MENÚ: {e}")

            print(f"{e}")

        finally:

            print("\nSistema activo...")


simulacion()
menu()