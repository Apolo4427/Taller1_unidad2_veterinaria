# Sistema de Gestión de Hospital Veterinario

## Integrantes del equipo

- Daniel Moreno Macías
- Nicole Ramírez Betancur
- Sergio Andrés Zapata Ruiz

## Descripción general de la solución

Nuestra solución propone una aplicación en Python orientada a objetos para representar el funcionamiento básico de un hospital veterinario. El sistema permite registrar clientes, asociarles mascotas, crear veterinarios, iniciar consultas, agregar tratamientos a cada consulta, generar facturas y procesar pagos por diferentes métodos.

La propuesta fue pensada como una aplicación de consola, lo que permite enfocarse directamente en la lógica del modelo sin depender de una interfaz gráfica. De esta manera, el usuario puede recorrer paso a paso el flujo principal del sistema y observar con claridad cómo interactúan las clases entre sí.

Además, la solución se estructuró separando la lógica en dos partes principales: por un lado, el archivo principal encargado del flujo de ejecución y del menú interactivo; por otro, el archivo que concentra las clases del dominio del problema. Esta organización facilita la lectura, el mantenimiento y la comprensión de la aplicación.

## Planteamiento de la solución

El sistema fue planteado a partir de las entidades más representativas del contexto veterinario:

- **Cliente**, que representa a la persona responsable de una o más mascotas.
- **Mascota**, que almacena la información básica del animal atendido.
- **Veterinario**, que representa al profesional que realiza la atención.
- **Consulta**, que conecta a la mascota con el veterininario y agrupa los tratamientos realizados.
- **Tratamiento**, que modela cada procedimiento o acción aplicada durante la consulta.
- **Factura**, que resume económicamente la atención brindada.
- **MetodoPago** y sus implementaciones, que permiten procesar el pago de distintas formas.

La lógica general del sistema sigue un flujo coherente con la operación básica de una clínica veterinaria:

1. Se registra un cliente.
2. Al cliente se le agregan una o varias mascotas.
3. Se registra un veterinario.
4. Se crea una consulta para una mascota atendida por un veterinario.
5. Dentro de la consulta se agregan tratamientos.
6. La consulta calcula su subtotal.
7. Se genera una factura.
8. La factura se paga utilizando un método de pago.
9. El sistema permite cambiar el método de pago para evidenciar el comportamiento polimórfico.

## Conceptos de Programación Orientada a Objetos evidenciados en la solución

### 1. Abstracción

La abstracción se evidencia en la clase **MetodoPago**, que define un comportamiento general para el procesamiento de pagos sin depender de una implementación concreta. Esto permite que la lógica del sistema trabaje con la idea de “un método de pago” como contrato general, dejando a cada clase hija la responsabilidad de definir cómo se ejecuta realmente el cobro.

### 2. Herencia

La herencia se observa en las clases **PagoEfectivo** y **PagoTarjeta**, que derivan de **MetodoPago**. Gracias a esta relación, ambas comparten una misma base conceptual, pero implementan el procesamiento del pago de manera distinta según el contexto.

### 3. Asociación

La asociación se evidencia en la relación entre **Veterinario** y **Mascota**, especialmente a través de la clase **Consulta**. Una consulta vincula temporalmente a ambos objetos para representar la atención médica. Esta relación es adecuada porque el veterinario interactúa con la mascota, pero no la contiene ni depende estructuralmente de ella.

### 4. Agregación

La agregación se ve en la relación entre **Cliente** y **Mascota**. El cliente mantiene una colección de mascotas dentro del sistema, lo que representa que existe una relación directa entre ambos. Sin embargo, conceptualmente la mascota sigue siendo una entidad propia dentro del modelo, por lo que esta relación se interpreta como una agregación.

### 5. Composición

La composición se refleja en la relación entre **Consulta** y **Tratamiento**. Cada consulta contiene una lista de tratamientos que pertenecen a esa atención específica. En otras palabras, los tratamientos tienen sentido dentro del contexto de la consulta, y por eso esta relación representa una composición dentro del modelo planteado.

### 6. Polimorfismo

El polimorfismo se evidencia en la clase **Factura**, específicamente cuando recibe un objeto de tipo **MetodoPago** para ejecutar el cobro. La factura no necesita saber si está trabajando con efectivo o tarjeta; simplemente invoca el mismo método y deja que cada implementación responda de acuerdo con su propia lógica. Esto permite cambiar el comportamiento del sistema sin modificar la clase factura.

## Funcionamiento de la aplicación

La aplicación funciona mediante un menú en consola con opciones numeradas. El usuario puede ir construyendo el flujo del sistema paso a paso.

### Flujo principal

- **Crear cliente:** permite registrar un nuevo cliente con su nombre y documento.
- **Registrar mascota:** permite seleccionar un cliente existente y agregarle una mascota.
- **Crear veterinario:** registra un veterinario con su nombre y licencia.
- **Iniciar consulta:** toma una mascota registrada y un veterinario disponible para crear una nueva consulta. Durante este proceso se pueden ingresar uno o varios tratamientos con su descripción y costo.
- **Generar y pagar factura:** toma la consulta realizada, calcula el total a pagar y permite procesar el pago con un método seleccionado.
- **Probar nuevamente el pago:** después del primer cobro, el sistema cambia el método de pago para demostrar que la factura puede trabajar con distintas implementaciones sin alterar su estructura interna.

## Resumen técnico de lo utilizado y por qué se utilizó

### Clase abstracta y módulo `abc`

Se utilizó el módulo `abc` para definir comportamientos abstractos en la jerarquía de pagos. Esto ayuda a garantizar que las clases concretas implementen el método esperado y refuerza la idea de contrato entre clases.

### Uso de `Decimal`

Para los costos y totales se utilizó **Decimal** en lugar de `float`, ya que los valores monetarios requieren mayor precisión. Esta decisión evita errores comunes de representación decimal y mejora la confiabilidad de los cálculos financieros.

### Uso de `__slots__`

En varias clases se utilizó `__slots__` para restringir los atributos válidos de cada objeto. Esto aporta mayor control sobre la estructura de las instancias, evita la creación accidental de atributos no definidos y hace más explícito el diseño del modelo.

### Uso de * en los metodos

En los metos de opto por usar * de tal manera que obligamos a indicar el nombre del argumento ingresado (a que parametro ira asignado ese argumento?), para dar una meyor claridad al momento de leer el codigo he implementar los metodos

### Estructura modular

La solución se organizó separando el archivo principal del archivo de clases. Esta división permite distinguir claramente entre:

- la lógica de interacción con el usuario,
- y la lógica del dominio del sistema.

Esto mejora la comprensión del proyecto y hace más limpia su presentación.

## Conclusión

La solución desarrollada modela de forma clara y coherente el funcionamiento básico de un hospital veterinario a través de clases relacionadas entre sí. El sistema permite recorrer un flujo completo desde el registro de clientes y mascotas hasta la atención médica, la generación de tratamientos y el pago final de la factura.

A nivel académico, el proyecto permite visualizar de forma práctica cómo aplicar conceptos fundamentales de la programación orientada a objetos dentro de un problema realista, logrando una solución entendible, organizada y funcional.