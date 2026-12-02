# Proyecto INEGI — Parte 1: Configuración inicial y conexión a SQL

Repositorio de la primera entrega para la materia **Programación para la Extracción de Datos** (UABC).  
En esta etapa solo se dejan listas las configuraciones base del proyecto: los parámetros para consultar la API del INEGI y la clase encargada de conectarse a SQL Server.

## Estructura del proyecto

```text
parte/
├── recoleccion.py     # Parámetros de la API del INEGI, configuración de SQL y clase ManejadorSQL
├── api_inegi/         # Carpeta destinada a guardar los archivos CSV en la siguiente entrega
└── README.md          # Documentación de esta primera parte
```

## ¿Qué incluye esta entrega?

- **`recoleccion.py` — Configuración general:**
  - Datos necesarios para armar la consulta a la API BISE 2.0 del INEGI (`API_TOKEN`, `INDICATOR_ID_LISTA`, `GEOGRAFIA`, `PARAMETRO_TIEMPO` y `URL_BASE`).
  - Diccionario `NOMBRES_INDICADORES` para asignar nombres claros a los 7 indicadores consultados.
  - Variables de conexión para la instancia local de SQL Server (`SERVER_NAME` y `DATABASE_NAME`).
- **`recoleccion.py` — Clase `ManejadorSQL`:**
  - Se conecta a SQL Server mediante `ODBC Driver 17 for SQL Server` y SQLAlchemy usando autenticación de Windows (`_crear_conexion`).
  - Incluye el método `guardar_tabla(df, nombre_tabla)` para subir un DataFrame directamente a una tabla.
- **Carpeta `api_inegi/`:**
  - Espacio reservado para almacenar los archivos CSV ya limpios en la Parte 2.

> **Nota:** Esta entrega abarca únicamente la configuración inicial y la conexión a base de datos. Todavía no contiene la lógica de extracción, limpieza ni el dashboard final.

## Requisitos

- Python 3.10 o superior
- `ODBC Driver 17 for SQL Server` instalado en el sistema
- Dependencias de Python:
  ```bash
  pip install requests pandas sqlalchemy pyodbc
  ```
