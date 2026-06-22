# Sistema de Gestión de Resultados de Lotería

**Asignatura:** Diseño y Desarrollo de Productos de Software  
**Universidad Nacional de Colombia - Sede Medellín | Facultad de Minas**

## Descripción

Aplicación de consola en Python para gestionar números de lotería con operaciones CRUD (Crear, Leer, Actualizar, Eliminar). Los datos se persisten en un archivo JSON.

## Estructura del Proyecto

```
loteria-gestion/
├── main.py                          # Punto de entrada (interfaz de consola)
├── src/
│   ├── modelo.py                    # Clase NumeroLoteria (dataclass)
│   ├── repositorio.py               # Capa de persistencia (JSON)
│   └── servicio.py                  # Lógica de negocio
├── tests/
│   ├── test_modelo.py               # Tests del modelo
│   ├── test_repositorio.py          # Tests del repositorio
│   └── test_servicio.py             # Tests del servicio
└── docs/
    ├── casos_de_uso.md              # Documentación de casos de uso
    └── diagramas/
        ├── casos_de_uso.puml        # Diagrama de casos de uso
        ├── ds_registrar.puml        # Diagrama de secuencia - Registrar
        ├── ds_actualizar.puml       # Diagrama de secuencia - Actualizar
        ├── ds_borrar.puml           # Diagrama de secuencia - Borrar
        └── ds_listar.puml           # Diagrama de secuencia - Listar
```

## Requisitos

- Python 3.10+
- pytest (para ejecutar tests)

## Instalación y Ejecución

```bash
# Clonar el repositorio
git clone <URL_DEL_REPOSITORIO>
cd loteria-gestion

# Ejecutar la aplicación
python main.py

# Ejecutar los tests
pip install pytest
pytest tests/ -v
```

## Funcionalidades

| # | Funcionalidad | Descripción |
|---|---------------|-------------|
| 1 | Registrar | Crea un nuevo número de lotería (4 dígitos + serie de 3 caracteres) |
| 2 | Actualizar | Modifica los datos de un número existente por su ID |
| 3 | Borrar | Elimina un número de lotería por su ID |
| 4 | Listar | Muestra todos los números registrados en formato tabla |

## Diagramas

Los diagramas PlantUML se encuentran en `docs/diagramas/`. Para visualizarlos:
- Usar la extensión PlantUML de VS Code
- Usar el servidor online: [PlantUML Web Server](http://www.plantuml.com/plantuml/uml)
- Instalar PlantUML localmente y generar imágenes con `plantuml docs/diagramas/*.puml`
