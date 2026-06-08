# 🏦 SecureWallet - Auditoría y Refactorización Nivel Avanzado

## 👨‍💻 Integrante

**Nicolás Santiago Bello Neira**
**Ficha ADSO:** 3203084

---

# 📋 Descripción del Proyecto

Este proyecto corresponde a la auditoría y refactorización del sistema financiero **SecureWallet**, un microservidor de transacciones bancarias desarrollado originalmente en Python.

El sistema presentaba múltiples problemas relacionados con arquitectura de software, validación de datos, seguridad y concurrencia. Como parte del proceso de auditoría se identificaron los riesgos existentes y posteriormente se implementó una solución basada en principios de **Clean Architecture**, modularización y buenas prácticas de desarrollo seguro.

---

# 🎯 Objetivos

* Identificar vulnerabilidades de seguridad presentes en el código original.
* Detectar problemas de concurrencia que pudieran generar inconsistencias financieras.
* Aplicar una arquitectura modular basada en responsabilidades únicas.
* Implementar validaciones robustas para las transacciones financieras.
* Proteger endpoints administrativos mediante mecanismos de autenticación.
* Garantizar una mejor mantenibilidad y escalabilidad del sistema.

---

# 🚨 Hallazgos de Auditoría

## 1. Violación del Principio de Responsabilidad Única

El archivo original `wallet-server.py` concentraba:

* Lógica HTTP
* Reglas de negocio
* Persistencia de datos
* Seguridad

### Impacto

El sistema presentaba un alto acoplamiento, dificultando el mantenimiento, las pruebas y la evolución futura del software.

---

## 2. Ausencia de Control de Concurrencia

Las operaciones financieras realizaban lectura y escritura directa sobre el archivo `accounts.json` sin ningún mecanismo de sincronización.

### Impacto

Múltiples solicitudes simultáneas podían provocar inconsistencias en los saldos y pérdida de integridad de los datos financieros.

---

## 3. Endpoint Administrativo Sin Protección

La ruta:

```text
/api/v1/accounts/admin/bypass-status
```

permitía modificar el estado de las cuentas sin ningún mecanismo de autenticación o autorización.

### Impacto

Un usuario no autorizado podía activar, bloquear o modificar cuentas arbitrariamente.

---

## 4. Validación Insuficiente de Datos

El sistema no validaba adecuadamente:

* Montos negativos.
* Tipos de datos incorrectos.
* Valores fuera de rango.

### Impacto

Posibilidad de corrupción de saldos y ejecución de operaciones inválidas.

---

## 5. Validación Incompleta de Estados

Únicamente se verificaba el estado de la cuenta origen durante las transferencias.

### Impacto

Era posible transferir fondos hacia cuentas bloqueadas o con restricciones operativas.

---

# 🏗️ Arquitectura Implementada

Se reorganizó el sistema siguiendo una arquitectura modular basada en capas.

```text
wallet-server-triage/
│
├── controllers/
│   └── wallet_controller.py
│
├── services/
│   └── transfer_service.py
│
├── repositories/
│   └── account_repository.py
│
├── middleware/
│   └── security.py
│
├── models/
│   └── account.py
│
├── utils/
│   ├── validators.py
│   └── locks.py
│
├── data/
│   └── accounts.json
│
├── docs/
│   └── triage_tecnico.md
│
├── app.py
└── wallet-server.py
```

---

# 🔒 Mejoras Implementadas

## Control de Concurrencia

Se implementó un mecanismo de exclusión mutua utilizando:

```python
threading.Lock()
```

para evitar condiciones de carrera durante las operaciones financieras.

---

## Validación de Montos

Se añadieron validaciones para:

* Tipos de datos inválidos.
* Montos negativos.
* Valores fuera de rango permitido.

---

## Validación de Estados

Ahora se verifica que tanto la cuenta origen como la cuenta destino se encuentren activas antes de procesar una transferencia.

---

## Seguridad de Endpoints

Se incorporó un middleware de autenticación basado en token para proteger operaciones administrativas críticas.

---

# 🚀 Tecnologías Utilizadas

* Python 3
* JSON
* GitHub
* Postman
* Visual Studio Code

---

# 📌 Documento con pruebas

https://docs.google.com/document/d/1x8mTZQCENucGeEQ3-jxHBvMoVg45WV9Am-ekjs0Aa0s/edit?usp=sharing

---

# 📌 Conclusión

La refactorización permitió transformar un sistema monolítico y vulnerable en una solución modular, más segura y preparada para escenarios de mantenimiento y escalabilidad. Se mitigaron riesgos relacionados con concurrencia, validación de datos y control de acceso, cumpliendo con los requisitos planteados para la auditoría de SecureWallet.
