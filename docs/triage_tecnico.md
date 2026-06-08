# TRIAGE TÉCNICO – SECUREWALLET

## Hallazgo 1 – Violación de Arquitectura Limpia

El archivo wallet_server.py concentra la capa HTTP, la lógica de negocio y la persistencia en un único módulo.

Impacto:
Alto acoplamiento, difícil mantenimiento y baja escalabilidad.

## Hallazgo 2 – Falta de Validación de Tipos

El sistema no valida adecuadamente los montos recibidos en las transferencias.

Impacto:
Posibles errores financieros, corrupción de saldos y operaciones fraudulentas.

## Hallazgo 3 – Validación Incompleta de Estados

Solo se verifica el estado de la cuenta origen.

Impacto:
Es posible transferir fondos hacia cuentas bloqueadas.

## Hallazgo 4 – Condición de Carrera

La lectura y escritura del archivo accounts.json ocurre sin sincronización.

Impacto:
Pérdida de consistencia financiera bajo solicitudes concurrentes.

## Hallazgo 5 – Endpoint Administrativo Sin Protección

El endpoint /api/v1/accounts/admin/bypass-status permite alterar estados sin autenticación.

Impacto:
Escalada de privilegios y modificación no autorizada de cuentas.
