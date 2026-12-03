# Proyecto INEGI — Parte 2: Extracción, limpieza y carga en SQL

Repositorio de la segunda entrega para la materia **Programación para la Extracción de Datos** (UABC).  
En esta etapa se retoman las configuraciones y la clase `ManejadorSQL` de la Parte 1 y se integra el flujo ETL completo: consulta a la API del INEGI, limpieza de datos y guardado tanto en archivos CSV como en SQL Server.

## Estructura del proyecto

```text
parte/
├── recoleccion.py     # Script ETL completo (configuración, ManejadorSQL, funciones ETL y bloque principal)
├── api_inegi/         # Carpeta con los 7 archivos CSV limpios generados por el proceso
│   ├── Hogares_con_Internet.csv
│   ├── Hogares_con_IoT.csv
│   ├── Hogares_con_Streaming.csv
│   ├── Hogares_con_TV_Paga.csv
│   ├── Usuarios_Celular.csv
│   ├── Usuarios_IoT.csv
│   └── Usuarios_Transacciones_Web.csv
└── README.md          # Documentación de esta segunda parte
```

## ¿Qué incluye esta entrega?

- **`recoleccion.py` — Configuración general y clase `ManejadorSQL`:**
  - Mantiene los parámetros de consulta a la API BISE 2.0 del INEGI (`API_TOKEN`, `INDICATOR_ID_LISTA`, `GEOGRAFIA`, `PARAMETRO_TIEMPO` y `URL_BASE`), el diccionario `NOMBRES_INDICADORES` y las variables de SQL Server (`SERVER_NAME` y `DATABASE_NAME`).
  - Conserva la clase `ManejadorSQL` con autenticación de Windows mediante `ODBC Driver 17 for SQL Server` y SQLAlchemy (`_crear_conexion`), además del método `guardar_tabla(df, nombre_tabla)` para subir cada DataFrame a una tabla.
- **`recoleccion.py` — Funciones ETL:**
  - `obtener_datos_inegi(url)`: realiza la petición GET a la API del INEGI y devuelve la respuesta en formato JSON.
  - `procesar_y_guardar_series(datos_json, carpeta_salida, nombres_map, db_class_instance)`: convierte cada serie en un DataFrame, renombra las columnas (`Fecha` y el nombre del indicador), pasa los valores a numérico, redondea, elimina nulos, guarda el CSV en `api_inegi/` y carga la tabla en SQL Server con `ManejadorSQL.guardar_tabla`.
- **`recoleccion.py` — Bloque principal (`__main__`):**
  - Instancia `ManejadorSQL`, comprueba que la conexión a base de datos esté disponible antes de continuar, asegura la carpeta `api_inegi/` y ejecuta la extracción y el procesamiento de los indicadores.
- **Carpeta `api_inegi/`:**
  - Incluye los 7 archivos `.csv` ya generados y limpios para revisarse directamente o consumirse en la Parte 3.

> **Nota:** Si al ejecutar `recoleccion.py` falla la conexión a SQL Server, el script detiene el proceso antes de consultar la API; de cualquier forma, los CSV generados ya se encuentran incluidos dentro de `api_inegi/`.

## Requisitos

- Python 3.10 o superior
- `ODBC Driver 17 for SQL Server` instalado en el sistema y acceso a la instancia configurada en `SERVER_NAME` / `DATABASE_NAME`
- Dependencias de Python:
  ```bash
  pip install requests pandas sqlalchemy pyodbc
  ```
- Ejecución desde la carpeta del proyecto:
  ```bash
  python recoleccion.py
  ```
