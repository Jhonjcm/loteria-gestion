# Informe de Desarrollo — Sistema de Gestión de Resultados de Lotería

**Asignatura:** Diseño y Desarrollo de Productos de Software  
**Facultad:** Facultad de Minas  
**Universidad:** Universidad Nacional de Colombia — Sede Medellín  
**Fecha:** Junio de 2026

---

## 1. Introducción

El presente documento describe el proceso de diseño, desarrollo y verificación de un sistema de gestión de resultados de lotería. El sistema permite realizar operaciones CRUD (Crear, Leer, Actualizar, Eliminar) sobre números de lotería mediante una interfaz de consola, con persistencia de datos en formato JSON.

El proyecto fue desarrollado siguiendo principios de diseño de software orientado a objetos, separación de responsabilidades por capas y desarrollo guiado por pruebas.

---

## 2. Objetivos

- Diseñar un sistema a partir de casos de uso y diagramas de secuencia.
- Implementar las operaciones de registro, actualización, eliminación y listado de números de lotería.
- Validar el comportamiento del sistema mediante pruebas unitarias automatizadas.
- Documentar el proceso mediante diagramas UML en PlantUML.

---

## 3. Alcance Funcional

| ID | Funcionalidad | Descripción |
|----|---------------|-------------|
| CU-01 | Registrar número | Permite crear un nuevo número de lotería (4 dígitos) con serie (3 caracteres), fecha de sorteo y premio. Valida unicidad de la combinación número-serie. |
| CU-02 | Actualizar número | Permite modificar los campos de un número existente identificado por su ID. Revalida los datos tras la modificación. |
| CU-03 | Borrar número | Elimina un registro del sistema dado su ID. |
| CU-04 | Listar números | Muestra todos los números registrados en formato de tabla con ID, número, serie, fecha, premio y estado ganador. |

---

## 4. Arquitectura del Sistema

El sistema sigue una **arquitectura en capas** con tres niveles de responsabilidad:

```
┌──────────────────────────────────┐
│          main.py (UI)            │  ← Interfaz de consola
├──────────────────────────────────┤
│      servicio.py (Negocio)       │  ← Lógica de negocio y validaciones
├──────────────────────────────────┤
│    repositorio.py (Persistencia) │  ← Almacenamiento en JSON
├──────────────────────────────────┤
│      modelo.py (Dominio)         │  ← Entidad NumeroLoteria
└──────────────────────────────────┘
```

### 4.1 Capa de Dominio — `modelo.py`

Define la entidad `NumeroLoteria` como un `dataclass` de Python con las siguientes propiedades:

| Atributo | Tipo | Restricción |
|----------|------|-------------|
| `numero` | `str` | Exactamente 4 dígitos numéricos |
| `serie` | `str` | Exactamente 3 caracteres |
| `fecha_sorteo` | `date` | Fecha válida |
| `premio` | `float` | No negativo (por defecto 0.0) |
| `ganador` | `bool` | Por defecto `False` |
| `id` | `int` | Asignado automáticamente por el repositorio |

Las validaciones se ejecutan en `__post_init__`, lo que garantiza que ninguna instancia inválida pueda existir en el sistema.

### 4.2 Capa de Persistencia — `repositorio.py`

La clase `RepositorioLoteria` gestiona el almacenamiento en un archivo JSON. Responsabilidades:

- Asignar IDs autoincrementales a cada registro.
- Serializar y deserializar objetos `NumeroLoteria` desde/hacia JSON.
- Proveer métodos: `registrar()`, `obtener()`, `listar()`, `actualizar()`, `borrar()`.
- Persistir automáticamente cada cambio al archivo.

### 4.3 Capa de Negocio — `servicio.py`

La clase `ServicioLoteria` encapsula la lógica de negocio:

- Verificar que no se registren números duplicados (misma combinación número + serie).
- Delegar las operaciones de persistencia al repositorio.
- Proveer una interfaz limpia para la capa de presentación.

### 4.4 Capa de Presentación — `main.py`

Interfaz de consola interactiva con menú de opciones. Se encarga exclusivamente de la entrada/salida de datos y la interacción con el usuario, delegando toda la lógica al servicio.

---

## 5. Casos de Uso

Los casos de uso completos con flujos principal y alternativo se encuentran en [`docs/casos_de_uso.md`](casos_de_uso.md). A continuación un resumen:

### CU-01: Registrar Número de Lotería
- **Actor:** Administrador
- **Flujo principal:** El usuario ingresa número, serie, fecha y premio. El sistema valida los datos, verifica que no exista duplicado y almacena el registro.
- **Flujo alternativo:** Datos inválidos o duplicado → mensaje de error.

### CU-02: Actualizar Número de Lotería
- **Actor:** Administrador
- **Flujo principal:** El usuario ingresa el ID, el sistema muestra datos actuales, el usuario modifica los campos deseados y el sistema valida y actualiza.
- **Flujo alternativo:** ID inexistente o datos inválidos → mensaje de error.

### CU-03: Borrar Número de Lotería
- **Actor:** Administrador
- **Flujo principal:** El usuario ingresa el ID y el sistema elimina el registro.
- **Flujo alternativo:** ID inexistente → mensaje de error.

### CU-04: Listar Números de Lotería
- **Actor:** Administrador
- **Flujo principal:** El sistema muestra una tabla con todos los registros.
- **Flujo alternativo:** Sin registros → mensaje informativo.

---

## 6. Diagramas UML

Todos los diagramas se encuentran en formato PlantUML en el directorio `docs/diagramas/`.

| Archivo | Tipo | Descripción |
|---------|------|-------------|
| `casos_de_uso.puml` | Casos de uso | Diagrama general del sistema con el actor Administrador y los 4 casos de uso principales. Incluye relación `<<include>>` con la validación de datos. |
| `ds_registrar.puml` | Secuencia | Flujo completo de registro: validación, verificación de duplicados, creación y persistencia. |
| `ds_actualizar.puml` | Secuencia | Flujo de actualización: búsqueda por ID, modificación de campos y revalidación. |
| `ds_borrar.puml` | Secuencia | Flujo de eliminación: búsqueda por ID y eliminación del registro. |
| `ds_listar.puml` | Secuencia | Flujo de consulta: obtención de todos los registros y presentación en tabla. |

Para visualizar los diagramas se puede utilizar:
- La extensión **PlantUML** de VS Code.
- El servidor en línea [PlantUML Web Server](http://www.plantuml.com/plantuml/uml) (copiar y pegar el contenido del archivo `.puml`).
- Generación local con el comando `plantuml docs/diagramas/*.puml`.

---

## 7. Pruebas

Se implementaron **23 pruebas unitarias** organizadas en tres archivos, cubriendo las tres capas del sistema:

### 7.1 Tests del Modelo (`tests/test_modelo.py`) — 7 tests

| Test | Verifica |
|------|----------|
| `test_crear_numero_valido` | Creación exitosa con valores por defecto |
| `test_numero_no_digitos` | Rechaza números con caracteres no numéricos |
| `test_numero_longitud_incorrecta` | Rechaza números con longitud distinta a 4 |
| `test_serie_longitud_incorrecta` | Rechaza series con longitud distinta a 3 |
| `test_premio_negativo` | Rechaza premios negativos |
| `test_numero_vacio` | Rechaza número vacío |
| `test_serie_vacia` | Rechaza serie vacía |

### 7.2 Tests del Repositorio (`tests/test_repositorio.py`) — 4 tests

| Test | Verifica |
|------|----------|
| `test_guardar_y_cargar` | Persistencia correcta: guardar y recuperar desde JSON |
| `test_registrar_asigna_id` | Asignación automática de ID |
| `test_borrar_y_verificar` | Eliminación efectiva de registros |
| `test_actualizar_campo` | Modificación parcial de campos |

### 7.3 Tests del Servicio (`tests/test_servicio.py`) — 12 tests

| Test | Verifica |
|------|----------|
| `test_registrar_numero` | Registro exitoso con datos válidos |
| `test_registrar_duplicado` | Rechazo de número-serie duplicado |
| `test_registrar_misma_numero_diferente_serie` | Mismo número con serie distinta es válido |
| `test_actualizar_premio` | Actualización del campo premio |
| `test_actualizar_ganador` | Actualización del campo ganador |
| `test_actualizar_inexistente` | Retorna `None` para ID inexistente |
| `test_borrar_existente` | Eliminación exitosa |
| `test_borrar_inexistente` | Retorna `False` para ID inexistente |
| `test_listar_vacio` | Lista vacía cuando no hay registros |
| `test_listar_multiples` | Lista correcta con múltiples registros |
| `test_obtener_por_id` | Búsqueda exitosa por ID |
| `test_obtener_inexistente` | Retorna `None` para ID inexistente |

### 7.4 Ejecución de las pruebas

```bash
pytest tests/ -v
```

Resultado esperado: **23 passed**.

---

## 8. Tecnologías Utilizadas

| Tecnología | Uso |
|------------|-----|
| Python 3.10+ | Lenguaje de programación |
| `dataclasses` | Definición del modelo de dominio |
| `json` | Persistencia de datos |
| `pytest` | Framework de pruebas unitarias |
| PlantUML | Modelado UML (casos de uso y secuencia) |
| Git / GitHub | Control de versiones y repositorio remoto |

---

## 9. Instrucciones de Instalación y Ejecución

### Requisitos previos
- Python 3.10 o superior instalado.
- `pip` disponible para instalar dependencias.

### Pasos

```bash
# 1. Clonar el repositorio
git clone <URL_DEL_REPOSITORIO>
cd loteria-gestion

# 2. Instalar dependencias de pruebas
pip install pytest

# 3. Ejecutar la aplicación
python main.py

# 4. Ejecutar las pruebas
pytest tests/ -v
```

---

## 10. Conclusiones

- Se diseñó e implementó un sistema funcional de gestión de lotería siguiendo una arquitectura en capas que separa responsabilidades de presentación, negocio, persistencia y dominio.
- Los casos de uso y diagramas de secuencia sirvieron como base para la implementación, garantizando trazabilidad entre el diseño y el código.
- Las 23 pruebas unitarias cubren tanto el camino feliz como los casos límite (datos inválidos, registros inexistentes, duplicados), lo que brinda confianza en la correctitud del sistema.
- La persistencia en JSON permite que los datos sobrevivan entre ejecuciones sin requerir un motor de base de datos externo.
