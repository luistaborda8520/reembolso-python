from modelo.enums import TipoAccion
from estado.interfaces import (IEstadoSolicitud, IPuedeEnviar,
                                IPuedeIniciarRevision, IPuedeEvaluar, IPuedeDecidir)

class EstadoBorrador(IEstadoSolicitud, IPuedeEnviar):
    def obtener_acciones_permitidas(self): return [TipoAccion.ENVIAR]
    def enviar(self, s):
        print(f"  [Borrador] Enviando solicitud {s.id}...")
        from estado.estados import EstadoEnviado
        s.cambiar_estado(EstadoEnviado())
        print(f"  [Borrador] Enviada. Nuevo estado: EstadoEnviado")

class EstadoEnviado(IEstadoSolicitud, IPuedeIniciarRevision):
    def obtener_acciones_permitidas(self): return [TipoAccion.INICIAR_REVISION]
    def iniciar_revision(self, s):
        print(f"  [Enviado] Iniciando revision de {s.id}...")
        s.cambiar_estado(EstadoEnRevision())
        print(f"  [Enviado] En revision.")

class EstadoEnRevision(IEstadoSolicitud, IPuedeEvaluar, IPuedeDecidir):
    def obtener_acciones_permitidas(self):
        return [TipoAccion.EVALUAR, TipoAccion.APROBAR, TipoAccion.RECHAZAR]
    def evaluar(self, s, evaluador):
        print(f"  [EnRevision] Evaluando reglas...")
        return evaluador.evaluar_todo(s)
    def aprobar(self, s):
        print(f"  [EnRevision] Aprobando {s.id}")
        s.cambiar_estado(EstadoAprobado())
    def rechazar(self, s):
        print(f"  [EnRevision] Rechazando {s.id}")
        s.cambiar_estado(EstadoRechazado())

class EstadoAprobado(IEstadoSolicitud):
    def obtener_acciones_permitidas(self): return []

class EstadoRechazado(IEstadoSolicitud):
    def obtener_acciones_permitidas(self): return []
