from abc import ABC, abstractmethod
from modelo.enums import TipoAccion

class IEstadoSolicitud(ABC):
    @abstractmethod
    def obtener_acciones_permitidas(self) -> list[TipoAccion]:
        pass

class IPuedeEnviar(ABC):
    @abstractmethod
    def enviar(self, solicitud) -> None:
        pass

class IPuedeIniciarRevision(ABC):
    @abstractmethod
    def iniciar_revision(self, solicitud) -> None:
        pass

class IPuedeEvaluar(ABC):
    @abstractmethod
    def evaluar(self, solicitud, evaluador):
        pass

class IPuedeDecidir(ABC):
    @abstractmethod
    def aprobar(self, solicitud) -> None:
        pass
    @abstractmethod
    def rechazar(self, solicitud) -> None:
        pass
