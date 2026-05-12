import logging
from excepciones_logs import ErrorSoftwareFJ, ErrorDatosInvalidos
from entidades import Cliente
from servicios import ReservaSala, AlquilerEquipo, AsesoriaEspecializada
from reservas import Reserva

def ejecutar_simulacion():
    print("=== INICIANDO SISTEMA INTEGRAL SOFTWARE FJ ===")
    print("Simulando 10 operaciones (Éxitos y Errores Controlados)\n")

    # Operación 1: Registro válido de cliente
    print("1. Intentando registrar cliente válido...")
    try:
        cliente1 = Cliente("C001", "Carlos Ramirez", "1090123456", "carlos@correo.com")
        print(f"Éxito: {cliente1.mostrar_informacion()}")
    except ErrorSoftwareFJ as e:
        print(f"Error capturado: {e}")

    # Operación 2: Registro inválido de cliente (Correo malo)
    print("\n2. Intentando registrar cliente con correo inválido...")
    try:
        cliente_malo = Cliente("C002", "Ana Lopez", "1090654321", "correo-sin-arroba.com")
    except ErrorSoftwareFJ as e:
        print(f"Error capturado correctamente: {e}")

    # Operación 3: Creación correcta de servicios
    print("\n3. Creando servicios disponibles...")
    sala_a = ReservaSala("S001", "Sala de Juntas VIP", 50000, 10)
    equipo_a = AlquilerEquipo("E001", "Proyector 4K", 80000, "Audiovisual")
    asesoria_a = AsesoriaEspecializada("A001", "Implementación de IA", 150000, "Tecnología")
    print(sala_a.describir_servicio())

    # Operación 4: Reserva exitosa (Sala con descuento)
    print("\n4. Procesando reserva exitosa de Sala...")
    try:
        reserva1 = Reserva("R001", cliente1, sala_a, 4, aplicar_descuento=True)
        reserva1.confirmar_reserva()
    except ErrorSoftwareFJ as e:
        print(f"Error: {e}")

    # Operación 5: Error grave - Parámetros de servicio inválidos (Horas negativas)
    print("\n5. Intentando calcular costo con horas negativas...")
    try:
        sala_a.calcular_costo(-2)
    except ErrorSoftwareFJ as e:
        print(f"Error capturado de forma segura: {e}")

    # Operación 6: Error - Servicio no disponible
    print("\n6. Intentando reservar un equipo en mantenimiento...")
    equipo_a.disponible = False # Simulamos que se dañó
    try:
        reserva2 = Reserva("R002", cliente1, equipo_a, 2)
        reserva2.confirmar_reserva()
    except ErrorSoftwareFJ as e:
        print(f"Error de disponibilidad manejado: {e}")

    # Operación 7: Reserva exitosa (Asesoría con impuestos)
    print("\n7. Procesando reserva exitosa de Asesoría...")
    try:
        reserva3 = Reserva("R003", cliente1, asesoria_a, 5, incluye_impuesto=True)
        reserva3.confirmar_reserva()
    except ErrorSoftwareFJ as e:
         print(f"Error: {e}")

    # Operación 8: Error grave - Creación de reserva con tipos de datos incorrectos
    print("\n8. Intentando crear reserva asignando un 'String' en vez de un Cliente...")
    try:
        reserva_mala = Reserva("R004", "Un texto, no un cliente", sala_a, 2)
    except ErrorSoftwareFJ as e:
        print(f"Error de validación bloqueó la falla del sistema: {e}")

    # Operación 9: Cancelación de reserva
    print("\n9. Cancelando reserva confirmada...")
    try:
        reserva1.cancelar_reserva()
    except ErrorSoftwareFJ as e:
        print(f"Error: {e}")

    # Operación 10: Error - Intentar cancelar una reserva ya cancelada
    print("\n10. Intentando cancelar una reserva que ya fue cancelada...")
    try:
        reserva1.cancelar_reserva()
    except ErrorSoftwareFJ as e:
        print(f"Error lógico capturado por la excepción: {e}")

    print("\n=== SIMULACIÓN FINALIZADA. EL PROGRAMA NUNCA SE DETUVO ===")
    print("Revisa el archivo 'errores.log' para ver la auditoría de los fallos.")

if __name__ == "__main__":
    ejecutar_simulacion()