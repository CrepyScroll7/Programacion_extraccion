# Reducción de las Desigualdades Económicas en México

Proyecto de análisis, extracción, almacenamiento en SQL y visualización de indicadores socioeconómicos de México obtenidos desde la API BISE 2.0 del INEGI, alineado con el **Objetivo de Desarrollo Sostenible 10 (ODS 10: Reducción de las Desigualdades)**.

## Características del proyecto

- **Cobertura geográfica:** 32 entidades federativas + total nacional (`33` regiones).
- **Indicadores:** 17 indicadores clave agrupados en población, pobreza y carencias sociales, clasificación de pobreza, empleo informal y actividad económica.
- **Temporalidad:** últimos 5 años disponibles por indicador y región (conservando el último trimestre disponible de cada año, `2,805` registros en total).
- **Almacenamiento en SQL:** los datos se almacenan en una base relacional SQL (`regiones`, `indicadores` y `valores`) mediante SQLite (`data/desigualdades_economicas.db`) y un respaldo en script SQL (`data/desigualdades_economicas.sql`), con soporte opcional para carga hacia SQL Server.
- **Visualización interactiva:** aplicación multipágina en **Streamlit** con gráficas interactivas en **Plotly** y análisis de tendencia con **Statsmodels**.

## Estructura del proyecto

```text
parte/
├── menu_principal.py                  # Menú en consola para ejecutar extracción, carga SQL Server o dashboard
├── extraccion_limpieza.py             # Consulta a la API del INEGI, limpieza y guardado en SQL local
├── db_local.py                        # Gestión de la base SQLite (.db) y reconstrucción desde el script (.sql)
├── carga_sql.py                       # Conexión e inserción de datos hacia Microsoft SQL Server (pyodbc)
├── app.py                             # Página principal del dashboard en Streamlit
├── pages/
│   ├── 1_pobreza_y_carencias.py       # Dashboard 1: Pobreza y carencias sociales
│   ├── 2_informalidad_y_genero.py     # Dashboard 2: Empleo informal y brecha de género
│   └── 3_evolucion_temporal.py        # Dashboard 3: Evolución temporal comparativa
├── data/
│   ├── desigualdades_economicas.db    # Base de datos SQLite con los registros limpios
│   └── desigualdades_economicas.sql   # Script SQL completo (esquema + INSERTs)
├── estructuradb_sql/
│   └── bd_desigualdades.sql           # Script DDL para crear la base DesigualdadesEconoMX en SQL Server
└── README.md
```

## Requisitos

- **Python 3.10 o superior** (recomendado Python 3.12).
- **Dependencias de Python:**
  ```bash
  pip install streamlit pandas plotly statsmodels requests pyodbc
  ```
- **Opcional (solo para carga en SQL Server):**
  - Instancia de Microsoft SQL Server activa.
  - Driver ODBC para SQL Server instalado y configuración del servidor/base en `carga_sql.py` (`SQLInserts(host, database, driver)`), ejecutando previamente `estructuradb_sql/bd_desigualdades.sql`.
  - *Nota:* El dashboard en Streamlit funciona de forma autónoma con la base SQL local (`SQLite` + `.sql`), sin requerir SQL Server instalado.

## Cómo ejecutarlo

### 1. Abrir el dashboard directamente (recomendado)
Desde la carpeta raíz del proyecto:
```bash
streamlit run app.py
```
Al iniciar, si `data/desigualdades_economicas.db` no existe, `db_local.py` lo reconstruye automáticamente a partir de `data/desigualdades_economicas.sql`.

### 2. Usar el menú principal en consola
```bash
python menu_principal.py
```
Opciones disponibles en el menú:
1. **Extracción y Limpieza de Datos:** consulta nuevamente la API del INEGI y actualiza `data/desigualdades_economicas.db` y `data/desigualdades_economicas.sql`.
2. **Carga de Datos a SQL Server:** lee los datos desde la base SQL local y los inserta en las tablas `regiones`, `indicadores` y `valores` de SQL Server.
3. **Visualización:** inicia la aplicación web en Streamlit (`app.py`).
4. **Salir:** cierra el programa.
