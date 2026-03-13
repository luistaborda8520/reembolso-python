from enum import Enum

class TipoDocumento(Enum):
    FACTURA  = "Factura"
    FORMULA  = "Formula"
    HISTORIA = "Historia"
    ORDEN    = "Orden"
    RESULTADO = "Resultado"

class TipoAccion(Enum):
    ENVIAR           = "Enviar"
    INICIAR_REVISION = "IniciarRevision"
    EVALUAR          = "Evaluar"
    APROBAR          = "Aprobar"
    RECHAZAR         = "Rechazar"
