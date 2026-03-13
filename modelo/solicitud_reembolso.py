from abc import ABC, abstractmethod
from datetime import datetime
from typing import TYPE_CHECKING

from modelo.enums import TipoDocumento

if TYPE_CHECKING:
    from estado.interfaces import IEstadoSolicitud

class SolicitudReembolso(ABC):
    def __init__(self, id_: str, valor_solicitado: float, fecha_evento: datetime,
                 prestador, paciente, documentos: list, estado_inicial: 'IEstadoSolicitud'):
        self.id = id_
        self.valor_solicitado = valor_solicitado
        self.fecha_evento = fecha_evento
        self.prestador = prestador
        self.paciente = paciente
        self.documentos = documentos
        self._estado_actual = estado_inicial

    def cambiar_estado(self, nuevo_estado: 'IEstadoSolicitud'):
        self._estado_actual = nuevo_estado

    def obtener_estado_actual(self) -> 'IEstadoSolicitud':
        return self._estado_actual

    @abstractmethod
    def obtener_monto_maximo_permitido(self) -> float:
        pass

    @abstractmethod
    def obtener_tipos_documentos_requeridos(self) -> list[TipoDocumento]:
        pass

    def __str__(self):
        return (f"{self.__class__.__name__}(id={self.id}, "
                f"valor=${self.valor_solicitado:,.0f}, "
                f"estado={self._estado_actual.__class__.__name__})")


# ── Subclases ──

class SolicitudMedicamento(SolicitudReembolso):
    def obtener_monto_maximo_permitido(self) -> float:
        return 500_000.0
    def obtener_tipos_documentos_requeridos(self) -> list[TipoDocumento]:
        return [TipoDocumento.FORMULA, TipoDocumento.FACTURA]

class SolicitudProcedimiento(SolicitudReembolso):
    def obtener_monto_maximo_permitido(self) -> float:
        return 2_000_000.0
    def obtener_tipos_documentos_requeridos(self) -> list[TipoDocumento]:
        return [TipoDocumento.ORDEN, TipoDocumento.HISTORIA, TipoDocumento.FACTURA]

class SolicitudUrgencias(SolicitudReembolso):
    def obtener_monto_maximo_permitido(self) -> float:
        return 5_000_000.0
    def obtener_tipos_documentos_requeridos(self) -> list[TipoDocumento]:
        return [TipoDocumento.HISTORIA, TipoDocumento.FACTURA, TipoDocumento.RESULTADO]

class SolicitudExamenDiagnostico(SolicitudReembolso):
    def obtener_monto_maximo_permitido(self) -> float:
        return 800_000.0
    def obtener_tipos_documentos_requeridos(self) -> list[TipoDocumento]:
        return [TipoDocumento.ORDEN, TipoDocumento.RESULTADO, TipoDocumento.FACTURA]
