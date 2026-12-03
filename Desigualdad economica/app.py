import pandas as pd
import streamlit as st

@st.cache_data
def cargar_datos():
    try:
        df = pd.read_csv(
            "data/desigualdades_economicas.csv",
            dtype={
                "id_geo": str,
                "id_indicador": str,
                "region_mx": str,
                "nombre_indicador": str
            }
        )

        # Normalizar tipos correctos
        df["fecha"] = df["fecha"].astype(int)
        df["trimestre"] = df["trimestre"].astype("Int64")  # permite NaN
        df["valor"] = pd.to_numeric(df["valor"], errors="coerce")
        # Renombrar columna para mantener consistencia
        df = df.rename(columns={"region_mx": "nombre_region"})


        return df
    except Exception as e:
        st.error(f"Error cargando datos: {e}")
        return pd.DataFrame()


# *★,°*:.☆/$:*.°★* 。Diseño y desarollo de la aplicación *★,°*:.☆/$:*.°★* 。

# Configuración de la página
st.set_page_config(
    page_title="Reducción de las Desigualdades Económicas en México",
    page_icon="🇲🇽",
    layout="wide",
    initial_sidebar_state="expanded")

#Ocultar menu predeterminado de Streamlit
hide_default_format = """
<style>
[data-testid="stSidebarNav"] {display: none;}
</style>
"""
st.markdown(hide_default_format, unsafe_allow_html=True)

# Título principal
st.title("🌎 Reducción de las Desigualdades Económicas en México")

# Menú principal en sidebar
st.sidebar.image(
    "https://flagcdn.com/w320/mx.png",
    width=150)
st.sidebar.title("Menú de Navegación")

# Navegación entre dashboards
st.sidebar.markdown("### Paginas Disponibles:")
st.sidebar.page_link("app.py", label="🏠 Bienvenida")
st.sidebar.page_link("pages/1_pobreza_y_carencias.py", label="📉 Pobreza y Carencias")
st.sidebar.page_link("pages/2_informalidad_y_genero.py", label="👥 Informalidad y Género")
st.sidebar.page_link("pages/3_evolucion_temporal.py", label="📈 Evolución Temporal")

st.divider()


# ☆*: .｡. o .｡.:*☆ PESTAÑA #1: INICIO ☆*: .｡. o .｡.:*☆

st.header("Bienvenido al Sistema de Monitoreo de Desigualdades Económicas")

col1, col2 = st.columns([3, 1])

with col1:
    st.markdown("""
        ### 📈 Objetivo del Proyecto

        Esta aplicación tiene como objetivo monitorear y analizar las desigualdades económicas 
        en México, proporcionando información actualizada y accesible para:

        - **Tomadores de decisiones** en política pública
        - **Investigadores** y académicos
        - **Organizaciones de la sociedad civil**
        - **Ciudadanos interesados** en el desarrollo económico

        ### 🎯 Objetivos de Desarrollo Sostenible

        Este proyecto se alinea con el **ODS 10: Reducción de las Desigualdades**, 
        contribuyendo al seguimiento de indicadores clave para medir el progreso 
        hacia una sociedad más justa e inclusiva.
        """)

with col2:
    st.image(
            "https://ods2030.com/wp-content/uploads/2025/09/ODS-10-_Reduccion-de-las-desigualdades-1024x768.webp",
            caption="ODS 10: Reducción de las Desigualdades")

st.markdown("---")

# Texto del documento:
st.subheader("📊 Contexto Nacional")

st.markdown("""
    ### ¿Por qué es importante medir las desigualdades?

    México enfrenta importantes desafíos en materia de desigualdad económica, 
    que se manifiestan en:

    1. **Disparidades regionales**: Grandes diferencias entre norte y sur
    2. **Brechas de género**: Diferencias en ingresos y oportunidades
    3. **Acceso desigual a servicios**: Salud, educación y vivienda
    4. **Empleo informal**: Alta proporción de trabajos sin protección social

    ### Metodología

    Los datos presentados en esta plataforma provienen de:
    - **Fuente principal**: INEGI (Instituto Nacional de Estadística y Geografía)
    - **Indicadores**: 17 indicadores socioeconómicos clave
    - **Cobertura**: 32 estados + total nacional
    - **Período**: Últimos 5 años disponibles
    - **Frecuencia**: Trimestral (manteniendo el último trimestre por año)
    """)

    # Cuadros de estadísticas
st.subheader("🧮 Datos Rápidos")

col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric(
            label="Estados Monitoreados",
            value="32",
            delta="+0"
    )

with col2:
    st.metric(
            label="Indicadores",
            value="17",
            delta="+0"
    )

with col3:
    st.metric(
            label="Años de Datos",
            value="5",
            delta="+0"
    )

with col4:
    st.metric(
            label="Total de Registros",
            value="≈ 2,880",
            delta="+0"
    )

# Información sobre los indicadores
st.markdown("---")
st.subheader("📋 Indicadores Disponibles")

indicadores_info = {
        "Población": [
            "total_poblacion",
            "poblacion_total_hombres",
            "poblacion_total_mujeres"
        ],
        "Pobreza y Carencias": [
            "poblacion_ingreso_inferior_linea_pobreza",
            "tt_personas_sin_servicios_salud",
            "tt_personas_tres_carencias_social",
            "tt_personas_una_carencias_social",
            "tt_personas_carencia_alimenticia",
            "tt_personas_carencia_vivienda"
        ],
        "Clasificación Pobreza": [
            "población_vulnerable_por_carencias_sociales",
            "población_situación_pobreza",
            "población_situación_pobreza_extrema"
        ],
        "Empleo Informal": [
            "población_ocupada_sector_informal",
            "mujeres_ocupadas_sector_informal",
            "hombres_ocupados_sector_informal"
        ],
        "Actividad Económica": [
            "población_economica_activa",
            "población_economica_no_activa"
        ]
}

for categoria, indicadores in indicadores_info.items():
    with st.expander(f"📁 {categoria}"):
        for ind in indicadores:
            st.write(f"• {ind.replace('_', ' ').title()}")

