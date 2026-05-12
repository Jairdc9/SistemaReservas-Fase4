from abc import ABC, abstractmethod
from excepciones_logs import ErrorDatosInvalidos

class EntidadFJ(ABC):
    """
    Clase abstracta que representa entidades generales del sistema.
    Obliga a las clases hijas a implementar el método mostrar_informacion.
    """
    def __init__(self, id_entidad):
        self._id_entidad = id_entidad

    @abstractmethod
    def mostrar_informacion(self):
        pass

class Cliente(EntidadFJ):
    """
    Clase Cliente con validaciones robustas y encapsulación de datos personales.
    """
    def __init__(self, id_entidad, nombre, identificacion, correo):
        super().__init__(id_entidad)
        # Encapsulación de atributos (privados usando __)
        self.__nombre = None
        self.__identificacion = None
        self.__correo = None
        
        # Usamos los métodos setters para aplicar las validaciones desde la creación
        self.set_nombre(nombre)
        self.set_identificacion(identificacion)
        self.set_correo(correo)

    # --- GETTERS Y SETTERS CON VALIDACIONES ROBUSTAS ---

    def get_nombre(self):
        return self.__nombre
        
    def set_nombre(self, nombre):
        if not nombre or not isinstance(nombre, str):
            # Usamos la excepción personalizada creada por el Estudiante 1
            raise ErrorDatosInvalidos("El nombre del cliente no puede estar vacío y debe ser texto.")
        self.__nombre = nombre

    def get_identificacion(self):
        return self.__identificacion
        
    def set_identificacion(self, identificacion):
        if not identificacion:
            raise ErrorDatosInvalidos("La identificación del cliente es obligatoria y no puede estar vacía.")
        self.__identificacion = identificacion

    def get_correo(self):
        return self.__correo
        
    def set_correo(self, correo):
        if "@" not in str(correo) or "." not in str(correo):
            raise ErrorDatosInvalidos(f"El correo electrónico '{correo}' no tiene un formato válido.")
        self.__correo = correo

    def mostrar_informacion(self):
        return f"Cliente: {self.__nombre} | ID: {self.__identificacion} | Correo: {self.__correo}"