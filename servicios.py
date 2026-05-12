from abc import ABC, abstractmethod
from excepciones_logs import ErrorDatosInvalidos, ErrorServicioNoDisponible

class Servicio(ABC):
    """
    Clase abstracta que define la estructura base para los servicios de Software FJ.
    """
    def __init__(self, id_servicio, nombre, costo_base):
        self.id_servicio = id_servicio
        self.nombre = nombre
        self.costo_base = costo_base
        self.disponible = True

    @abstractmethod
    def calcular_costo(self):
        """Método abstracto que deberá ser sobrescrito (Polimorfismo)."""
        pass

    @abstractmethod
    def describir_servicio(self):
        """Método abstracto para describir las características del servicio."""
        pass

# --- SERVICIOS ESPECIALIZADOS (HERENCIA Y POLIMORFISMO) ---

class ReservaSala(Servicio):
    """Servicio 1: Reservas de salas."""
    def __init__(self, id_servicio, nombre, costo_base, capacidad):
        super().__init__(id_servicio, nombre, costo_base)
        self.capacidad = capacidad

    # Simulando SOBRECARGA de métodos con parámetros opcionales
    def calcular_costo(self, horas, aplicar_descuento=False):
        if horas <= 0:
            raise ErrorDatosInvalidos("Las horas de reserva de la sala deben ser mayores a cero.")
        if not self.disponible:
            raise ErrorServicioNoDisponible(f"La sala '{self.nombre}' no se encuentra disponible en este momento.")
        
        costo_total = self.costo_base * horas
        if aplicar_descuento:
            costo_total *= 0.90  # Aplica un 10% de descuento
        return costo_total

    def describir_servicio(self):
        return f"Sala: {self.nombre} | Capacidad: {self.capacidad} personas | Costo base x hora: ${self.costo_base}"

class AlquilerEquipo(Servicio):
    """Servicio 2: Alquiler de equipos."""
    def __init__(self, id_servicio, nombre, costo_base, tipo_equipo):
        super().__init__(id_servicio, nombre, costo_base)
        self.tipo_equipo = tipo_equipo

    # Simulando SOBRECARGA de métodos
    def calcular_costo(self, dias, seguro_adicional=False):
        if dias <= 0:
            raise ErrorDatosInvalidos("Los días de alquiler deben ser mayores a cero.")
        if not self.disponible:
            raise ErrorServicioNoDisponible(f"El equipo '{self.nombre}' está en mantenimiento.")
        
        costo_total = self.costo_base * dias
        if seguro_adicional:
            costo_total += 50000  # Costo fijo adicional por seguro contra daños
        return costo_total

    def describir_servicio(self):
        return f"Equipo: {self.nombre} ({self.tipo_equipo}) | Costo base x día: ${self.costo_base}"

class AsesoriaEspecializada(Servicio):
    """Servicio 3: Asesorías especializadas."""
    def __init__(self, id_servicio, nombre, costo_base, area_experta):
        super().__init__(id_servicio, nombre, costo_base)
        self.area_experta = area_experta

    # Simulando SOBRECARGA de métodos con cálculo de impuestos
    def calcular_costo(self, horas_asesoria, incluye_impuesto=True):
        if horas_asesoria <= 0:
            raise ErrorDatosInvalidos("Las horas de asesoría deben ser mayores a cero.")
        
        costo_total = self.costo_base * horas_asesoria
        if incluye_impuesto:
            costo_total *= 1.19  # Agrega el 19% de IVA (Impuesto)
        return costo_total

    def describir_servicio(self):
        return f"Asesoría: {self.nombre} | Área: {self.area_experta} | Costo base x hora: ${self.costo_base}"