import requests
import pandas as pd
import os
import pydoc
import urllib
from sqlalchemy import create_engine

# =======================================================================
# 1. CONFIGURACIÓN DEL PROYECTO Y PARÁMETROS DE LA API
# =======================================================================

# Token personal para consultar la API del INEGI
API_TOKEN = "58cab149-c8ec-2bdc-929c-d198018a7215"

# Lista de IDs de los indicadores que se van a descargar
INDICATOR_ID_LISTA = "8999998853,6206972696,6206972691,6206972692,8999998854,6207129517,6207131411"

# Filtros de consulta para la API
GEOGRAFIA = "00"  # "00" corresponde al total nacional
PARAMETRO_TIEMPO = "false"  # "false" solicita toda la serie histórica disponible

# Diccionario para traducir cada ID del INEGI a un nombre descriptivo
NOMBRES_INDICADORES = {
    "6206972696": "Hogares_con_Streaming",
    "6206972691": "Hogares_con_TV_Paga",
    "6206972692": "Hogares_con_Internet",
    "8999998853": "Hogares_con_IoT",
    "8999998854": "Usuarios_IoT",
    "6207129517": "Usuarios_Transacciones_Web",
    "6207131411": "Usuarios_Celular"
}

# Endpoint armado para obtener los indicadores en JSON (API BISE 2.0)
URL_BASE = (
    f"https://www.inegi.org.mx/app/api/indicadores/desarrolladores/jsonxml/INDICATOR/{INDICATOR_ID_LISTA}/es/"
    f"{GEOGRAFIA}/{PARAMETRO_TIEMPO}/BISE/2.0/{API_TOKEN}?type=json"
)

# Parámetros de conexión a la instancia local de SQL Server
SERVER_NAME = r'DIEGO_PC\SQLEXPRESS'
DATABASE_NAME = 'inegi_db'


# =======================================================================
# 2. CONEXIÓN Y CARGA DE DATOS EN SQL SERVER
# =======================================================================

class ManejadorSQL:
    """Administra la conexión con SQL Server y la escritura de DataFrames."""

    def __init__(self, server, database):
        self.server = server
        self.database = database
        self.engine = None
        self._crear_conexion()

    def _crear_conexion(self):
        """Inicializa el motor de SQLAlchemy usando autenticación de Windows."""
        params = urllib.parse.quote_plus(
            f"DRIVER={{ODBC Driver 17 for SQL Server}};"
            f"SERVER={self.server};"
            f"DATABASE={self.database};"
            f"Trusted_Connection=yes;"
        )
        connection_string = f"mssql+pyodbc:///?odbc_connect={params}"

        try:
            self.engine = create_engine(connection_string)
            # Se abre una conexión breve para comprobar que el servidor responda
            with self.engine.connect() as conn:
                print(f"[SQL] Conexión exitosa a: {self.server} -> {self.database}")
        except Exception as e:
            print(f"\n[ERROR CRÍTICO] No se pudo conectar a SQL Server.")
            print(f"Detalle del error: {e}")
            self.engine = None

    def guardar_tabla(self, df, nombre_tabla):
        """Inserta un DataFrame en la tabla indicada; si ya existe, la reemplaza."""
        if self.engine is None:
            return "Sin conexión a BD"

        try:
            df.to_sql(name=nombre_tabla, con=self.engine, if_exists='replace', index=False)
            return "Cargado en SQL Server OK"
        except Exception as e:
            return f"Error SQL: {e}"
