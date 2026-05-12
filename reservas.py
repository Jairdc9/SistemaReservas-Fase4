import logging
from excepciones_logs import ErrorDatosInvalidos, ErrorReserva
from entidades import Cliente
from servicios import Servicio

class Reserva:
    """
    Clase Reserva que integra cliente, servicio, duración y estado[cite: 25].
    Implementa manejo avanzado de excepciones para garantizar estabilidad.
    """
    def __init__(self, id_reserva, cliente, servicio, duracion, **kwargs):
        # Validaciones de integración
        if not isinstance(cliente, Cliente):
            raise ErrorDatosInvalidos("El cliente proporcionado no es un objeto válido de tipo Cliente.")
        if not isinstance(servicio, Servicio):
            raise ErrorDatosInvalidos("El servicio proporcionado no es un objeto válido de tipo Servicio.")
        if duracion <= 0:
            raise ErrorDatosInvalidos("La duración de la reserva debe ser mayor a cero.")
            
        self.id_reserva = id_reserva
        self.cliente = cliente
        self.servicio = servicio
        self.duracion = duracion
        self.opciones_adicionales = kwargs # Permite recibir parámetros opcionales para los servicios
        self.estado = "Pendiente"
        self.costo_total = 0.0

    def confirmar_reserva(self):
        """Procesa y confirma la reserva usando bloques try/except/else/finally."""
        print(f"\n--- Procesando Reserva {self.id_reserva} ---")
        try:
            # Intentamos calcular el costo simulando el paso de parámetros según el tipo de servicio
            if self.servicio.__class__.__name__ == "ReservaSala":
                descuento = self.opciones_adicionales.get('aplicar_descuento', False)
                self.costo_total = self.servicio.calcular_costo(self.duracion, aplicar_descuento=descuento)
                
            elif self.servicio.__class__.__name__ == "AlquilerEquipo":
                seguro = self.opciones_adicionales.get('seguro_adicional', False)
                self.costo_total = self.servicio.calcular_costo(self.duracion, seguro_adicional=seguro)
                
            elif self.servicio.__class__.__name__ == "AsesoriaEspecializada":
                impuesto = self.opciones_adicionales.get('incluye_impuesto', True)
                self.costo_total = self.servicio.calcular_costo(self.duracion, incluye_impuesto=impuesto)
            else:
                self.costo_total = self.servicio.calcular_costo(self.duracion)

        except Exception as e:
            self.estado = "Fallida"
            # Encadenamiento de excepciones: capturamos el error original y lanzamos uno específico de Reserva 
            raise ErrorReserva(f"Fallo al confirmar la reserva. Detalle: {str(e)}") from e
        
        else:
            # El bloque 'else' se ejecuta SOLO si el 'try' fue completamente exitoso 
            self.estado = "Confirmada"
            print(f"Éxito: Reserva confirmada para {self.cliente.get_nombre()}. Costo total: ${self.costo_total:,.2f}")
            
        finally:
            # El bloque 'finally' se ejecuta SIEMPRE, ocurra un error o no, ideal para liberar recursos o auditar 
            logging.info(f"Intento de confirmación finalizado para reserva {self.id_reserva}. Estado actual: {self.estado}")
            print(f"Auditoría: Operación de reserva {self.id_reserva} finalizada (Bloque finally ejecutado).")

    def cancelar_reserva(self):
        """Cancela la reserva si está en estado válido[cite: 25]."""
        if self.estado == "Cancelada":
            raise ErrorReserva("La reserva ya se encontraba cancelada previamente.")
        self.estado = "Cancelada"
        self.costo_total = 0.0
        print(f"Reserva {self.id_reserva} ha sido cancelada exitosamente.")