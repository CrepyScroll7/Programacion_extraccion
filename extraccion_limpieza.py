#Librerias necesarias
import requests
import pandas as pd
import time
from db_local import guardar_en_sql

#Diccionario con nombre del indicador y su ID según la API de INEGI
ids_indicadores = {
    "total_poblacion":"1002000001",
    "poblacion_total_hombres": "1002000002",
    "poblacion_total_mujeres": "1002000003",
    "poblacion_ingresoinf_linea_pobreza": "8999998738",
    "tt_personas_sin_servicios_salud": "8999998744",
    "tt_personas_tres_carencias_social": "8999998746",
    "tt_personas_una_carencias_social":"8999998747",
    "tt_personas_carencia_alimenticia" :"8999998740",
    "tt_personas_carencia_vivienda" :"8999998742",
    "poblacion_vulnerable_por_cs": "8999998750",
    "poblacion_situacion_pobreza": "8999998751",
    "poblacion_sit_pobreza_extre": "8999998752",
    "poblacion_ocupada_sect_informal": "6200093709",
    "mujeres_ocupadas_sect_informal": "6200093715",
    "hombres_ocupados_sect_informal":"6200093716",
    "poblacion_econom_activa": "6200093960",
    "poblacion_econom_no_activa": "6200032077"
}

#Diccionario con los estados y su ID geografico usados en la API
id_estados = {
    "00": "México",
    "01": "Aguascalientes",
    "02": "Baja California",
    "03": "Baja California Sur",
    "04": "Campeche",
    "05": "Coahuila",
    "06": "Colima",
    "07": "Chiapas",
    "08": "Chihuahua",
    "09": "Ciudad de México",
    "10": "Durango",
    "11": "Guanajuato",
    "12": "Guerrero",
    "13": "Hidalgo",
    "14": "Jalisco",
    "15": "Estado de México",
    "16": "Michoacán",
    "17": "Morelos",
    "18": "Nayarit",
    "19": "Nuevo León",
    "20": "Oaxaca",
    "21": "Puebla",
    "22": "Querétaro",
    "23": "Quintana Roo",
    "24": "San Luis Potosí",
    "25": "Sinaloa",
    "26": "Sonora",
    "27": "Tabasco",
    "28": "Tamaulipas",
    "29": "Tlaxcala",
    "30": "Veracruz",
    "31": "Yucatán",
    "32": "Zacatecas"
}

#Token de acceso a la API
token = "94b957b1-e154-657b-9c9f-3def61c24acf"

def consulta_api(id_indicador,id_geografico, reintentos = 6):

    url = (
        f"https://www.inegi.org.mx/app/api/indicadores/desarrolladores/jsonxml/INDICATOR/"
        f"{id_indicador}/es/{id_geografico}/false/BISE/2.0/{token}?type=json"
    )

    #Reintenta la solicitud en caso de error de conexión
    for intento in range(1, reintentos + 1):
        try:
            response = requests.get(url, timeout=10)
            response.raise_for_status()
            return response.json(), None

        except requests.exceptions.RequestException as error:
            print(f"Error en conexión (intento {intento}/{reintentos}) para indicador {id_indicador} - {id_geografico}")

            #Si se agotan los intentos, regresa el error
            if intento == reintentos:
                return None, {
                    "mensaje_error": str(error),
                    "url": url
                }

            time.sleep(1)

def limpiar_respuesta_api(response_json, id_indicador, id_geo, nombre_indicador):

    #Extrae la lista de observaciones del indicador
    series = response_json["Series"][0]["OBSERVATIONS"]
    filas = []

    #Convertimos cada observación en filas del df
    for obs in series:
        times = obs.get("TIME_PERIOD")
        parts = times.split("/")
        year = int(parts[0])
        trimestre = int(parts[1]) if len(parts) > 1 else None
        value = obs.get("OBS_VALUE")
        value = float(value) if value not in (None, "") else None

        filas.append([year, trimestre, id_geo, id_estados[id_geo], id_indicador, nombre_indicador, value])

    #Convierte la lista de filas en un DataFrame
    df = pd.DataFrame(
        filas,
        columns=["fecha", "trimestre", "id_geo", "region_mx", "id_indicador", "nombre_indicador", "valor"]
    )

    #Ordena para encontrar el trimestre más reciente de cada año
    df = df.sort_values(["fecha", "trimestre"], ascending=False)

    #Mantiene solo un registro por año (el más reciente)
    df = df.drop_duplicates(subset=["fecha"], keep="first")

    #Filtra los ultimos 5 años disponibles
    df = df.sort_values("fecha", ascending=False).head(5)

    return df

def construir_df_completo():

    lista_filas = []
    print("\n==== Iniciando proceso de extracción ====\n")

    #Recorre cada estado y cada indicador para realizar la extracción
    for id_geo, nombre in id_estados.items():
        if id_geo == "00":
            print(f"> Procesando país: {nombre} ({id_geo})...")
        else:
            print(f"> Procesando estado: {nombre} ({id_geo})...")

        for nombre_indicador, id_indicador in ids_indicadores.items():
            json_data, error = consulta_api(id_indicador, id_geo)

            if error or json_data is None:
                print(f"Error obteniendo {nombre_indicador} en {nombre}")
                continue

            #Limpia y normaliza los atos obtenidos de la API
            df_limpio = limpiar_respuesta_api(
                json_data,
                id_indicador,
                id_geo,
                nombre_indicador
            )
            lista_filas.append(df_limpio)
    #Une todos los df en uno solo
    df_final = pd.concat(lista_filas, ignore_index=True)

    #Guarda los datos en la base SQLite (.db) y exporta el script (.sql)
    guardar_en_sql(df_final, id_estados, ids_indicadores)
    print("\nBase SQL generada: data/desigualdades_economicas.db y data/desigualdades_economicas.sql")
    return df_final

def run():
    df = construir_df_completo()
    return df


