El sistema permite gestionar clientes, servicios y reservas.
La información se maneja mediante objetos, listas y archisvos logs.

El sistema permite:
-Registrar clientes
-Crear servicios
-Crear reservas
-Cancelar reservas
-Calcular costos de servicios
-Validar datos
-Manejar errores mediante excepciones
-Registrar errores y eventos en el archivo logs.txt

El sistema maneja tres tipos de servicios:
-Reserva de salas
-Alquiler de equipos
-Asesoría especializadas

POO utilizado en el sistema:

Abstraccion:
Se utilizaron clases abstractas como:
-Entidad
-Servicio

Herencia:
Las clases de servicios heredan de la clase servicio

Polimorfismo
Cada servicio implementa sus propios metodos para calcular costos y mostrar descripciones

Encapsulacion:
La clase cliente utiliza atributos privados para proteger la información

Manejo de excepciones:
El sistema implementa:
-try
-except
-else
-finally
-excepciones personalizadas

En el archivo logs.txt se registran los errores que se presenten


El sistema realiza varias operaciones automaticas para demostrar:
-Registro valido
-Registro invalido
-Reservas exitosas
-Reservas fallidas
-Manejo de errores
-Estabilidad del sistema
