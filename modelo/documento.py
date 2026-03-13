from modelo.enums import TipoDocumento

class Documento:
    def __init__(self, tipo: TipoDocumento, path: str):
        self.tipo = tipo
        self.path = path

    def __str__(self):
        return f"Documento(tipo={self.tipo.value}, path={self.path})"
