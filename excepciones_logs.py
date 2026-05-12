import logging

# Configuración básica para el manejo de archivos de logs
# Todo error detectado se registrará en 'errores.log' [cite: 18]
logging.basicConfig(
    filename='errores.log',
    level=logging.ERROR,
    format='%(asctime)s - %(levelname)s - %(message)s'
)

# --- CLASES DE EXCEPCIONES PERSONALIZADAS ---

class ErrorSoftwareFJ(Exception):
    """Clase base abstracta para todas las excepciones del Sistema FJ."""
    pass

class ErrorDatosInvalidos(ErrorSoftwareFJ):
    """Excepción lanzada cuando hay datos inválidos o parámetros faltantes[cite: 19]."""
    def __init__(self, mensaje="Los datos proporcionados no son válidos."):
        self.mensaje = mensaje
        super().__init__(self.mensaje)
        logging.error(f"ErrorDatosInvalidos: {self.mensaje}") # Registra en el log

class ErrorServicioNoDisponible(ErrorSoftwareFJ):
    """Excepción lanzada cuando se intenta usar un servicio no disponible[cite: 19]."""
    def __init__(self, mensaje="El servicio solicitado no se encuentra disponible."):
        self.mensaje = mensaje
        super().__init__(self.mensaje)
        logging.error(f"ErrorServicioNoDisponible: {self.mensaje}")

class ErrorReserva(ErrorSoftwareFJ):
    """Excepción lanzada cuando hay intentos de reserva incorrectos[cite: 19]."""
    def __init__(self, mensaje="Operación de reserva no permitida o incorrecta."):
        self.mensaje = mensaje
        super().__init__(self.mensaje)
        logging.error(f"ErrorReserva: {self.mensaje}")

