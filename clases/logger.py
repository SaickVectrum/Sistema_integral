from datetime import datetime

def registrar_log(mensaje):

    with open("logs.txt", "a", encoding="utf-8") as archivo:

        archivo.write(
            f"[{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}] {mensaje}\n"
        )