class Prestador:
    def __init__(self, id_: str, nombre: str, habilitado: bool):
        self.id = id_
        self.nombre = nombre
        self.habilitado = habilitado

    def __str__(self):
        return f"Prestador(id={self.id}, nombre={self.nombre}, habilitado={self.habilitado})"
