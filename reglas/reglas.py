from datetime import datetime
from reglas.i_regla import IRegla
from modelo.resultado_evaluacion import ResultadoEvaluacion

class ReglaConsistenciaDatos(IRegla):
    def evaluar(self, s) -> ResultadoEvaluacion:
        r = ResultadoEvaluacion()
        if s.valor_solicitado <= 0:
            r.agregar_razon("Valor solicitado debe ser mayor a 0")
        if s.paciente is None:
            r.agregar_razon("Sin paciente asociado")
        if s.prestador is None:
            r.agregar_razon("Sin prestador asociado")
        return r

class ReglaVentanaTemporal(IRegla):
    DIAS_MAX = 90
    def evaluar(self, s) -> ResultadoEvaluacion:
        r = ResultadoEvaluacion()
        dias = (datetime.now() - s.fecha_evento).days
        if dias > self.DIAS_MAX:
            r.agregar_razon(f"Fuera de ventana temporal ({dias} dias, max={self.DIAS_MAX})")
        return r

class ReglaMontoMaximo(IRegla):
    def evaluar(self, s) -> ResultadoEvaluacion:
        r = ResultadoEvaluacion()
        max_ = s.obtener_monto_maximo_permitido()
        if s.valor_solicitado > max_:
            r.agregar_razon(f"Valor ${s.valor_solicitado:,.0f} excede maximo ${max_:,.0f}")
        return r

class ReglaProveedorHabilitado(IRegla):
    def evaluar(self, s) -> ResultadoEvaluacion:
        r = ResultadoEvaluacion()
        if not s.prestador.habilitado:
            r.agregar_razon(f"Prestador '{s.prestador.nombre}' no esta habilitado")
        return r

class ReglaDocumentacionMinima(IRegla):
    def evaluar(self, s) -> ResultadoEvaluacion:
        r = ResultadoEvaluacion()
        presentes = [doc.tipo for doc in s.documentos]
        for req in s.obtener_tipos_documentos_requeridos():
            if req not in presentes:
                r.agregar_razon(f"Falta documento requerido: {req.value}")
        return r
