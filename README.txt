SISTEMA DE REEMBOLSOS MEDICOS - Python
=======================================

REQUISITOS:
  Python 3.10 o superior (usa type hints modernos)

EJECUTAR:
  python main.py

ESTRUCTURA:
  main.py          <- Punto de entrada con datos quemados
  modelo/          <- Clases del dominio (Solicitud, Paciente, etc.)
  estado/          <- Patron State (Borrador, Enviado, EnRevision, etc.)
  reglas/          <- Reglas de negocio (IRegla + implementaciones)
  motor/           <- MotorReglasReembolso (orquestador)

SOLICITUDES DE PRUEBA:
  SOL-001  Medicamento     -> APROBADA
  SOL-002  Urgencias       -> RECHAZADA (monto excede)
  SOL-003  Examen          -> RECHAZADA (prestador inhabilitado)
  SOL-004  Procedimiento   -> RECHAZADA (faltan documentos)
