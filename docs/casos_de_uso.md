# Documentación de Casos de Uso - Sistema de Gestión de Lotería

## Información General

- **Proyecto:** Sistema de Gestión de Resultados de Lotería
- **Asignatura:** Diseño y Desarrollo de Productos de Software
- **Universidad:** Universidad Nacional de Colombia - Sede Medellín
- **Facultad:** Facultad de Minas

---

## CU-01: Registrar Número de Lotería

| Campo | Descripción |
|-------|-------------|
| **Caso de uso** | Registrar número de lotería |
| **Actor** | Administrador |
| **Precondiciones** | El sistema está en ejecución |
| **Postcondiciones** | El número queda almacenado con un ID único |

### Flujo Principal
1. El administrador selecciona la opción "Registrar número de lotería".
2. El sistema solicita: número (4 dígitos), serie (3 caracteres), fecha del sorteo y premio.
3. El administrador ingresa los datos.
4. El sistema valida que el número tenga 4 dígitos y la serie 3 caracteres.
5. El sistema verifica que no exista un número con la misma combinación número-serie.
6. El sistema almacena el número y muestra el ID asignado.

### Flujos Alternativos
- **4a.** Si los datos son inválidos, el sistema muestra un mensaje de error y vuelve al paso 2.
- **5a.** Si ya existe un número con esa combinación, el sistema muestra "Ya existe" y vuelve al paso 2.

---

## CU-02: Actualizar Número de Lotería

| Campo | Descripción |
|-------|-------------|
| **Caso de uso** | Actualizar número de lotería |
| **Actor** | Administrador |
| **Precondiciones** | Existe al menos un número registrado |
| **Postcondiciones** | Los campos modificados quedan actualizados |

### Flujo Principal
1. El administrador selecciona "Actualizar número de lotería".
2. El sistema solicita el ID del número a actualizar.
3. El administrador ingresa el ID.
4. El sistema muestra los datos actuales del número.
5. El sistema solicita los nuevos valores (se conservan los actuales si se dejan en blanco).
6. El administrador ingresa los nuevos valores.
7. El sistema valida los datos y actualiza el registro.

### Flujos Alternativos
- **4a.** Si el ID no existe, el sistema muestra "No se encontró" y regresa al menú.
- **7a.** Si los nuevos datos son inválidos, muestra error y vuelve al paso 5.

---

## CU-03: Borrar Número de Lotería

| Campo | Descripción |
|-------|-------------|
| **Caso de uso** | Borrar número de lotería |
| **Actor** | Administrador |
| **Precondiciones** | Existe al menos un número registrado |
| **Postcondiciones** | El número se elimina del sistema |

### Flujo Principal
1. El administrador selecciona "Borrar número de lotería".
2. El sistema solicita el ID del número a borrar.
3. El administrador ingresa el ID.
4. El sistema elimina el registro y muestra confirmación.

### Flujos Alternativos
- **4a.** Si el ID no existe, el sistema muestra "No se encontró".

---

## CU-04: Listar Números de Lotería

| Campo | Descripción |
|-------|-------------|
| **Caso de uso** | Listar números de lotería |
| **Actor** | Administrador |
| **Precondiciones** | El sistema está en ejecución |
| **Postcondiciones** | Se muestran todos los números registrados |

### Flujo Principal
1. El administrador selecciona "Listar números de lotería".
2. El sistema consulta todos los números registrados.
3. El sistema muestra una tabla con: ID, número, serie, fecha, premio y estado ganador.

### Flujos Alternativos
- **3a.** Si no hay registros, muestra "No hay números registrados".
