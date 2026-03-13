class Paciente:
    def __init__(self, id_: str, edad: int):
        self.id = id_
        self.edad = edad

    def __str__(self):
        return f"Paciente(id={self.id}, edad={self.edad})"
