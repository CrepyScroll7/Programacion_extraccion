#Librerias necesarias
import pyodbc
import pandas as pd

#Clase para realizar la conexión y desconexión al servidor SQL Server
class SQLConnect:
    def __init__(self, host, database, driver):
        self.host = host
        self.database = database
        self.driver = driver
        self.conexion = None

    def conectar(self):
        try:
            self.conexion = pyodbc.connect(
                f"DRIVER={{{self.driver}}};"
                f"SERVER={self.host};"
                f"DATABASE={self.database};"
                f"Trusted_Connection=yes;"
            )
            print("Conexión establecida correctamente.")
            return self.conexion
        except pyodbc.Error as e:
            print(e)
            return None

    def desconectar(self):
        if self.conexion:
            self.conexion.close()
            print("Conexión sql cerrada")
        else:
            print("No hay ninguna conexión activa para cerrar.")


class SQLInserts(SQLConnect):

    #Inserta los estados/pais a la tabla regiones
    def insertar_regiones(self, dicc_estados):
        try:
            cursor = self.conexion.cursor()
            sql = "INSERT INTO regiones(id_geografico, nombre_region) VALUES(?,?)"

            for id_geo, nombre in dicc_estados.items():
                cursor.execute(sql, (id_geo, nombre))
            self.conexion.commit()
            print("Datos insertados para tabla regiones")
        except Exception as e:
            print(e)
    #Inserta los indicadores usados en la tabla indicadores
    def insertar_indicadores(self, dicc_indicadores):
        try:
            cursor = self.conexion.cursor()
            sql = "INSERT INTO indicadores(id_indicador, nombre_indicador) VALUES(?,?)"

            for nombre, id_indicador in dicc_indicadores.items():
                cursor.execute(sql, (id_indicador, nombre))
            self.conexion.commit()
            print("Datos insertados para tabla indicadores")

        except Exception as e:
            print(e)
    #Inserta los valores numericos de cada indicador y region
    def insertar_valores(self, df):
        try:

            cursor = self.conexion.cursor()

            sql = "INSERT INTO valores(id_geografico, id_indicador, fecha, valor) VALUES(?,?,?,?)"

            for _, fila in df.iterrows():
                #Normaliza el ID geografico para asegurar que siempre tenga 2 dígitos
                id_geo = str(fila["id_geo"]).zfill(2)

                cursor.execute(sql, (
                    id_geo,                                            #ID del Estado/Pais
                    str(fila["id_indicador"]),                         #ID del Indicador
                    int(fila["fecha"]),                                #Año
                    float(fila["valor"]) if pd.notna(fila["valor"]) else None  #Valor numerico
                ))
            self.conexion.commit()
            print("Datos insertados para tabla valores")
        except Exception as e:
            print(e)

def run():
    #Lee los datos desde la base SQL local generada en la extracción
    from db_local import cargar_desde_sql
    df = cargar_desde_sql()

    #Importa los diccionarios definidos en el archivo de extracción_limpieza
    from extraccion_limpieza import id_estados, ids_indicadores

    #Inserte aquí sus parametros de conexión deacuerdo a su servidor sql:
    conexion = SQLInserts("LAPTOPHP15\\SERVER", "DesigualdadesEconoMX", "SQL Server")
    conexion.conectar()

    #Inserta datos en el orden correcto, respetando las claves foráneas
    conexion.insertar_regiones(id_estados)
    conexion.insertar_indicadores(ids_indicadores)
    conexion.insertar_valores(df)

    conexion.desconectar()
