from __future__ import annotations
from decimal import Decimal # usaremos Decimal para evitar inpreciones por suma de flotantes como (python -c "print(0.1 +0.2)" que da como resultado 0.30000000000000004)
from abc import ABC, abstractmethod

class Cliente():
    __slots__ = ("nombre", "documento", "mascotas") # usamos __slots__ para restringir los atributos de cada clase

    def __init__(self, *, nombre: str, documento: str, mascotas: list[Mascota] | None = None) -> None:
        self.nombre = nombre
        self.documento = documento
        # Agregación: El cliente tiene Mascotas. Si no se provee la lista al instanciar, inicia vacía.
        self.mascotas = mascotas if mascotas is not None else [] 

    def add_mascota(self, *, mascota: Mascota) -> str:
        if mascota is not None:
            self.mascotas.append(mascota)
            return f"Mascota '{mascota.nombre}' agregada con éxito para el cliente '{self.nombre}'."
        return "Error: No se puede agregar una mascota nula."
    
class Mascota():
    __slots__ = ("nombre", "especie")

    def __init__(self, *, nombre: str, especie: str) -> None:
        self.nombre = nombre 
        self.especie = especie

    def get_info(self) -> str:
        return f"'{self.nombre}' (Especie: {self.especie})"
    
class Veterinario():
    __slots__ = ("nombre", "licencia")

    def __init__(self, *, nombre: str, licencia: str) -> None:
        self.nombre = nombre
        self.licencia = licencia

    def atender(self, *, mascota: Mascota) -> str:
        # Asociación: El veterinario interactúa con la mascota sin ser su "dueño" estructural.
        return f"El Dr. {self.nombre} (Lic.: {self.licencia}) está revisando a {mascota.get_info()}"
    
class Tratamiento():
    __slots__ = ("descripcion", "costo")

    def __init__(self, *, descripcion: str, costo: Decimal | str | float) -> None:
        self.descripcion = descripcion
        # Convertimos a Decimal desde el inicio para garantizar precisión financiera
        self.costo = Decimal(str(costo))

class Consulta():
    __slots__ = ("id", "mascota", "veterinario", "tratamientos")

    _id_num: int = 1 # Atributo estático (pertenece a la clase, no a la instancia)

    def __init__(self, *, mascota: Mascota, veterinario: Veterinario, tratamientos: list[Tratamiento] | None = None) -> None:
        self.mascota = mascota
        self.veterinario = veterinario
        # Composición: La consulta es dueña del ciclo de vida de los tratamientos.
        self.tratamientos = tratamientos if tratamientos is not None else [] 
        
        self.id = Consulta._id_num
        Consulta._id_num += 1 

    def add_tratamiento(self, *, tratamiento: Tratamiento) -> str:
        if tratamiento is not None:
            self.tratamientos.append(tratamiento)
            return f"Tratamiento '{tratamiento.descripcion}' agregado con éxito a la consulta #{self.id}"
        return "Error: No se puede agregar un tratamiento nulo a la consulta"
    
    def calcular_subtotal(self) -> Decimal:
        if len(self.tratamientos) < 1:
            return Decimal("0.00")
        
        total: Decimal = Decimal("0.00")
        for tratamiento in self.tratamientos:
            total += tratamiento.costo 

        return total

# --- INTERFAZ DE PAGO --- o clase abstracta
class MetodoPago(ABC):
    @abstractmethod
    def procesar_pago(self, *, monto: Decimal) -> str:
        """Se encarga de procesar un pago, según un método. Las clases hijas deben implementarlo."""
        pass

# --- CLASES HIJAS (Herencia y Polimorfismo) ---
class PagoEfectivo(MetodoPago):
    def procesar_pago(self, *, monto: Decimal) -> str:
        return f"[CAJA] Transacción aprobada en EFECTIVO por la cantidad de ${monto:.2f}"

class PagoTarjeta(MetodoPago):
    __slots__ = ("numero_tarjeta",)

    def __init__(self, *, numero_tarjeta: str) -> None:
        # solo guardamos los ultimos 4 dígitos
        self.numero_tarjeta = numero_tarjeta[-4:]

    def procesar_pago(self, *, monto: Decimal) -> str:
        return f"[BANCO] Transacción aprobada con TARJETA terminada en {self.numero_tarjeta} por ${monto:.2f}"

class Factura():
    __slots__ = ("consulta", "total")

    def __init__(self, *, consulta: Consulta) -> None:
        self.consulta = consulta
        self.total = consulta.calcular_subtotal()
    
    def pagar(self, *, metodo_pago: MetodoPago) -> str:
        # Polimorfismo: Llamamos a procesar_pago sin importar qué objeto específico nos inyecten.
        return metodo_pago.procesar_pago(monto=self.total)
    
    def generar(self) -> str:
        lineas = [
            "\n" + "="*40,
            f"FACTURA VETERINARIA - CONSULTA #{self.consulta.id}",
            f"Cliente/Mascota: {self.consulta.mascota.get_info()}",
            f"Atendido por: Dr. {self.consulta.veterinario.nombre}",
            "-"*40
        ]
        for t in self.consulta.tratamientos:
            lineas.append(f" > {t.descripcion.ljust(25)} ${t.costo:.2f}")
        
        lineas.append("-"*40)
        lineas.append(f" TOTAL A PAGAR:".ljust(28) + f"${self.total:.2f}")
        lineas.append("="*40 + "\n")
        
        return "\n".join(lineas)



