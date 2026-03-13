from datetime import datetime, timedelta

from modelo.enums import TipoDocumento, TipoAccion
from modelo.prestador import Prestador
from modelo.paciente import Paciente
from modelo.documento import Documento
from modelo.solicitud_reembolso import (
    SolicitudMedicamento, SolicitudUrgencias,
    SolicitudExamenDiagnostico, SolicitudProcedimiento
)
from estado.estados import EstadoBorrador
from reglas.evaluador_de_reglas import EvaluadorDeReglas
from reglas.reglas import (
    ReglaConsistenciaDatos, ReglaVentanaTemporal,
    ReglaMontoMaximo, ReglaProveedorHabilitado, ReglaDocumentacionMinima
)
from motor.motor_reglas_reembolso import MotorReglasReembolso


def main():
    print("=" * 50)
    print("   SISTEMA DE REEMBOLSOS MEDICOS")
    print("=" * 50)
    print()

    # ── Datos quemados ──
    clinica  = Prestador("P001", "Clinica del Norte", True)
    farmacia = Prestador("P002", "Farmacia Sin Registro", False)

    carlos = Paciente("PAC001", 35)
    martha = Paciente("PAC002", 62)

    now = datetime.now()

    # SOL-001: Medicamento válida
    sol1 = SolicitudMedicamento(
        "SOL-001", 150_000.0, now - timedelta(days=5),
        clinica, carlos,
        [Documento(TipoDocumento.FORMULA,  "/docs/formula_001.pdf"),
         Documento(TipoDocumento.FACTURA,  "/docs/factura_001.pdf")],
        EstadoBorrador()
    )

    # SOL-002: Urgencias - monto excede máximo ($9M > $5M)
    sol2 = SolicitudUrgencias(
        "SOL-002", 9_000_000.0, now - timedelta(days=2),
        clinica, martha,
        [Documento(TipoDocumento.HISTORIA,  "/docs/historia_002.pdf"),
         Documento(TipoDocumento.FACTURA,   "/docs/factura_002.pdf"),
         Documento(TipoDocumento.RESULTADO, "/docs/resultado_002.pdf")],
        EstadoBorrador()
    )

    # SOL-003: Examen - prestador NO habilitado
    sol3 = SolicitudExamenDiagnostico(
        "SOL-003", 300_000.0, now - timedelta(days=1),
        farmacia, carlos,
        [Documento(TipoDocumento.ORDEN,    "/docs/orden_003.pdf"),
         Documento(TipoDocumento.RESULTADO,"/docs/resultado_003.pdf"),
         Documento(TipoDocumento.FACTURA,  "/docs/factura_003.pdf")],
        EstadoBorrador()
    )

    # SOL-004: Procedimiento - documentos incompletos
    sol4 = SolicitudProcedimiento(
        "SOL-004", 800_000.0, now - timedelta(days=7),
        clinica, martha,
        [Documento(TipoDocumento.FACTURA, "/docs/factura_004.pdf")],  # faltan ORDEN e HISTORIA
        EstadoBorrador()
    )

    # ── Motor con todas las reglas ──
    evaluador = EvaluadorDeReglas()
    evaluador.add_rule(ReglaConsistenciaDatos())
    evaluador.add_rule(ReglaVentanaTemporal())
    evaluador.add_rule(ReglaMontoMaximo())
    evaluador.add_rule(ReglaProveedorHabilitado())
    evaluador.add_rule(ReglaDocumentacionMinima())

    motor = MotorReglasReembolso(evaluador)

    for s in [sol1, sol2, sol3, sol4]:
        print("-" * 50)
        print(f"Solicitud : {s}")
        print(f"Tipo      : {type(s).__name__}")
        print(f"Paciente  : {s.paciente}")
        print(f"Prestador : {s.prestador}")
        print(f"Valor     : ${s.valor_solicitado:,.0f}  (max: ${s.obtener_monto_maximo_permitido():,.0f})")
        print(f"Docs req  : {[d.value for d in s.obtener_tipos_documentos_requeridos()]}")
        print()

        motor.ejecutar_accion(s, TipoAccion.ENVIAR)
        motor.ejecutar_accion(s, TipoAccion.INICIAR_REVISION)
        motor.ejecutar_accion(s, TipoAccion.EVALUAR)

        print(f"  >>> Estado final: {type(s.obtener_estado_actual()).__name__}")
        print()

    print("=" * 50)
    print("   FIN DEL PROCESO")
    print("=" * 50)


if __name__ == "__main__":
    main()
