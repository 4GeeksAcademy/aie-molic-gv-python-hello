# Todo List — Command Line Application

Español | [English](README.md)

Una pequeña aplicación interactiva de línea de comandos para gestionar una lista personal de tareas. Permite añadir, consultar y eliminar tareas, y conservarlas entre ejecuciones mediante un archivo CSV.

## Funcionalidades

- Añadir una tarea con un título no vacío.
- Mostrar las tareas con sus posiciones numeradas.
- Eliminar una tarea indicando su posición.
- Guardar la lista actual o volver a cargarla cuando se desee.
- Cargar automáticamente las tareas al iniciar y guardarlas al salir.
- Gestionar opciones de menú y posiciones de tarea no válidas.

## Tecnologías

- Python 3.15 o superior
- Biblioteca estándar de Python: `csv`
- [uv](https://docs.astral.sh/uv/) para gestionar el proyecto y su entorno de Python

## Requisitos y configuración

Instala Python 3.15 o superior y [uv](https://docs.astral.sh/uv/getting-started/installation/). Desde el directorio del proyecto, sincroniza el entorno:

```bash
uv sync
```

La aplicación solo utiliza la biblioteca estándar de Python; no requiere paquetes externos en tiempo de ejecución.

## Ejecución

Desde el directorio del proyecto, inicia la aplicación interactiva con:

```bash
uv run main.py
```

Selecciona una opción del menú introduciendo su número:

1. **Añadir tarea**: introduce un título. Se rechazan los títulos vacíos.
2. **Mostrar tareas**: muestra las tareas actuales con sus posiciones numeradas.
3. **Eliminar tarea**: introduce la posición de la tarea que quieres eliminar. Debe ser válida.
4. **Guardar tareas**: escribe la lista actual en `todos.csv`.
5. **Cargar tareas**: reemplaza la lista en memoria por el contenido de `todos.csv`.
6. **Salir**: guarda la lista actual y cierra la aplicación.

## Persistencia de tareas

Al iniciar, la aplicación lee `todos.csv` desde el directorio actual del proyecto. Cada fila del CSV almacena una tarea. La opción **Cargar tareas** vuelve a leer el archivo y reemplaza la lista que está en memoria. Las opciones **Guardar tareas** y **Salir** escriben la lista actual en el archivo, sustituyendo su contenido anterior. Si el archivo no existe al iniciar, la aplicación indica que no hay tareas guardadas; se crea la primera vez que se guardan tareas o se sale de la aplicación.

## Estructura del proyecto

- `main.py`: menú, operaciones de tareas y lectura y escritura del CSV.
- `todos.csv`: lista de tareas persistida.
- `pyproject.toml`: metadatos del proyecto y requisito de versión de Python.
- `uv.lock`: estado bloqueado del entorno del proyecto.
- `.python-version`: versión de Python seleccionada para el proyecto.

## Validación funcional manual

Se realizó una validación manual en un directorio temporal mediante la aplicación interactiva. La sesión comprobó la carga inicial, la visualización, el alta y la eliminación de una tarea, el guardado, la recarga y visualización de la lista guardada, y la salida con guardado. El archivo `todos.csv` del proyecto quedó intacto.
