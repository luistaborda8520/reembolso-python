class ResultadoEvaluacion:
    def __init__(self):
        self.esta_aprobado: bool = True
        self.razones_rechazo: list[str] = []

    def agregar_razon(self, razon: str):
        self.esta_aprobado = False
        self.razones_rechazo.append(razon)

    def __str__(self):
        return f"ResultadoEvaluacion(aprobado={self.esta_aprobado}, razones={self.razones_rechazo})"
