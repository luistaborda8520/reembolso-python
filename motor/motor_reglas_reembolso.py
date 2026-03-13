from modelo.enums import TipoAccion
from estado.interfaces import IPuedeEnviar, IPuedeIniciarRevision, IPuedeEvaluar, IPuedeDecidir

class MotorReglasReembolso:
    def __init__(self, evaluador):
        self.evaluador = evaluador

    def obtener_acciones_permitidas(self, s) -> list[TipoAccion]:
        return s.obtener_estado_actual().obtener_acciones_permitidas()

    def ejecutar_accion(self, s, accion: TipoAccion):
        estado = s.obtener_estado_actual()
        if accion == TipoAccion.ENVIAR:
            if isinstance(estado, IPuedeEnviar):
                estado.enviar(s)
            else:
                print(f"  [Motor] ENVIAR no permitido en {type(estado).__name__}")

        elif accion == TipoAccion.INICIAR_REVISION:
            if isinstance(estado, IPuedeIniciarRevision):
                estado.iniciar_revision(s)
            else:
                print(f"  [Motor] INICIAR_REVISION no permitido en {type(estado).__name__}")

        elif accion == TipoAccion.EVALUAR:
            if isinstance(estado, IPuedeEvaluar):
                res = estado.evaluar(s, self.evaluador)
                print(f"  [Motor] Resultado: {res}")
                if res.esta_aprobado:
                    self.ejecutar_accion(s, TipoAccion.APROBAR)
                else:
                    self.ejecutar_accion(s, TipoAccion.RECHAZAR)
            else:
                print(f"  [Motor] EVALUAR no permitido en {type(estado).__name__}")

        elif accion == TipoAccion.APROBAR:
            if isinstance(estado, IPuedeDecidir):
                estado.aprobar(s)

        elif accion == TipoAccion.RECHAZAR:
            if isinstance(estado, IPuedeDecidir):
                estado.rechazar(s)

    def evaluar_solicitud(self, s):
        return self.evaluador.evaluar_todo(s)
