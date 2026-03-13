from modelo.resultado_evaluacion import ResultadoEvaluacion

class EvaluadorDeReglas:
    def __init__(self):
        self._reglas = []

    def add_rule(self, regla):
        self._reglas.append(regla)

    def evaluar_todo(self, solicitud) -> ResultadoEvaluacion:
        resultado_final = ResultadoEvaluacion()
        for regla in self._reglas:
            parcial = regla.evaluar(solicitud)
            if not parcial.esta_aprobado:
                for razon in parcial.razones_rechazo:
                    resultado_final.agregar_razon(razon)
        return resultado_final
