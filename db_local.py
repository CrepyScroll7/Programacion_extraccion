import os
import sqlite3
import pandas as pd

DB_PATH = os.path.join("data", "desigualdades_economicas.db")
SQL_DUMP_PATH = os.path.join("data", "desigualdades_economicas.sql")


def _crear_esquema(conn):
    """Crea las tablas relacionales en SQLite si no existen."""
    conn.executescript(
        """
        PRAGMA foreign_keys = ON;

        CREATE TABLE IF NOT EXISTS regiones (
            id_geografico TEXT PRIMARY KEY,
            nombre_region TEXT NOT NULL
        );

        CREATE TABLE IF NOT EXISTS indicadores (
            id_indicador TEXT PRIMARY KEY,
            nombre_indicador TEXT NOT NULL
        );

        CREATE TABLE IF NOT EXISTS valores (
            id_geografico TEXT NOT NULL,
            id_indicador TEXT NOT NULL,
            fecha INTEGER NOT NULL,
            trimestre INTEGER NULL,
            valor REAL NULL,
            PRIMARY KEY (id_geografico, id_indicador, fecha),
            FOREIGN KEY (id_geografico) REFERENCES regiones(id_geografico),
            FOREIGN KEY (id_indicador) REFERENCES indicadores(id_indicador)
        );
        """
    )


def guardar_en_sql(df, id_estados, ids_indicadores, db_path=DB_PATH, sql_dump_path=SQL_DUMP_PATH):
    """Guarda el DataFrame normalizado en una base SQLite (.db) y exporta el script (.sql)."""
    os.makedirs(os.path.dirname(db_path), exist_ok=True)
    if os.path.exists(db_path):
        os.remove(db_path)

    with sqlite3.connect(db_path) as conn:
        _crear_esquema(conn)

        regiones_rows = [(str(id_geo).zfill(2), str(nombre)) for id_geo, nombre in id_estados.items()]
        conn.executemany(
            "INSERT INTO regiones (id_geografico, nombre_region) VALUES (?, ?)",
            regiones_rows,
        )

        indicadores_rows = [(str(id_ind), str(nombre)) for nombre, id_ind in ids_indicadores.items()]
        conn.executemany(
            "INSERT INTO indicadores (id_indicador, nombre_indicador) VALUES (?, ?)",
            indicadores_rows,
        )

        valores_rows = [
            (
                str(fila["id_geo"]).zfill(2),
                str(fila["id_indicador"]),
                int(fila["fecha"]),
                int(fila["trimestre"]) if pd.notna(fila["trimestre"]) else None,
                float(fila["valor"]) if pd.notna(fila["valor"]) else None,
            )
            for _, fila in df.iterrows()
        ]
        conn.executemany(
            "INSERT OR REPLACE INTO valores (id_geografico, id_indicador, fecha, trimestre, valor) "
            "VALUES (?, ?, ?, ?, ?)",
            valores_rows,
        )
        conn.commit()

        if sql_dump_path:
            os.makedirs(os.path.dirname(sql_dump_path), exist_ok=True)
            with open(sql_dump_path, "w", encoding="utf-8") as f:
                for line in conn.iterdump():
                    f.write(f"{line}\n")


def _asegurar_db(db_path=DB_PATH, sql_dump_path=SQL_DUMP_PATH):
    """Reconstruye el archivo .db desde el script .sql si aún no existe."""
    if os.path.exists(db_path):
        return
    if not os.path.exists(sql_dump_path):
        raise FileNotFoundError(
            f"No se encontró ni '{db_path}' ni '{sql_dump_path}'. Ejecuta primero la extracción."
        )
    os.makedirs(os.path.dirname(db_path), exist_ok=True)
    with open(sql_dump_path, "r", encoding="utf-8") as f:
        script_sql = f.read()
    with sqlite3.connect(db_path) as conn:
        conn.executescript(script_sql)


def cargar_desde_sql(db_path=DB_PATH, sql_dump_path=SQL_DUMP_PATH):
    """Carga los datos desde SQLite en el formato esperado por los dashboards y carga_sql."""
    _asegurar_db(db_path, sql_dump_path)
    query = """
        SELECT
            v.fecha,
            v.trimestre,
            v.id_geografico AS id_geo,
            r.nombre_region AS region_mx,
            v.id_indicador,
            i.nombre_indicador,
            v.valor
        FROM valores v
        INNER JOIN regiones r ON v.id_geografico = r.id_geografico
        INNER JOIN indicadores i ON v.id_indicador = i.id_indicador
        ORDER BY v.id_geografico, v.id_indicador, v.fecha DESC
    """
    with sqlite3.connect(db_path) as conn:
        df = pd.read_sql_query(query, conn)

    df["id_geo"] = df["id_geo"].astype(str).str.zfill(2)
    df["id_indicador"] = df["id_indicador"].astype(str)
    df["region_mx"] = df["region_mx"].astype(str)
    df["nombre_indicador"] = df["nombre_indicador"].astype(str)
    df["fecha"] = df["fecha"].astype(int)
    df["trimestre"] = pd.to_numeric(df["trimestre"], errors="coerce").astype("Int64")
    df["valor"] = pd.to_numeric(df["valor"], errors="coerce")
    return df
