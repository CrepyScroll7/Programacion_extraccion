import streamlit as st
import pandas as pd
import plotly.express as px
import statsmodels.api as sm
import warnings
warnings.filterwarnings("ignore")

    # ☆*: .｡. o .｡.:*☆ ☆*: .｡. o .｡.:*☆
    #   DASHBOARD 2: Empleo Informal
    # ☆*: .｡. o .｡.:*☆ ☆*: .｡. o .｡.:*☆

# Configuración de la página
st.set_page_config(page_title="Informalidad y Género", layout="wide")
st.session_state["hide_pages"] = True


# Ocultar menú predeterminado de Streamlit
hide_default_format = """
<style>
[data-testid="stSidebarNav"] {display: none;}
</style>
"""
st.markdown(hide_default_format, unsafe_allow_html=True)


# Menú lateral izquierdo personalizado
st.sidebar.image(
    "https://flagcdn.com/w320/mx.png",
    width=150)
st.sidebar.title("Menú de Navegación")
st.sidebar.page_link("app.py", label="🏠 Bienvenida")
st.sidebar.page_link("pages/1_pobreza_y_carencias.py", label="📉 Pobreza y Carencias")
st.sidebar.page_link("pages/2_informalidad_y_genero.py", label="👥 Informalidad y Género")
st.sidebar.page_link("pages/3_evolucion_temporal.py", label="📈 Evolución Temporal")

# Función para cargar y normalizar los datos
@st.cache_data
def cargar_datos():
    df = pd.read_csv("data/desigualdades_economicas.csv")

    # Normalización de columnas para evitar inconsistencias
    df["id_geo"] = df["id_geo"].astype(str).str.zfill(2)
    df["id_indicador"] = df["id_indicador"].astype(int)
    df["fecha"] = df["fecha"].astype(str).str[:4].astype(int)
    df["valor"] = pd.to_numeric(df["valor"], errors="coerce")

    return df

# Cargar datos
df = cargar_datos()

# Título principal del dashboard
st.header("👥 Dashboard 2: Empleo Informal y Género")

# Filtros
st.sidebar.markdown("---")
st.sidebar.subheader("🔍 Filtros del Dashboard")

# Filtro por región
regiones = sorted(df["region_mx"].unique())
region_seleccionada = st.sidebar.selectbox("Selecciona región:", regiones)

# Filtrar datos por región seleccionada
df_region = df[df["region_mx"] == region_seleccionada]

#Indicadores claves
indicadores_empleo = [
    "poblacion_ocupada_sect_informal",
    "mujeres_ocupadas_sect_informal",
    "hombres_ocupados_sect_informal"
]
df_empleo = df_region[df_region["nombre_indicador"].isin(indicadores_empleo)]

# Correlación: Informalidad vs Pobreza
st.subheader("📌 Informalidad vs Pobreza (Correlación)")

# Extraer el indicador de pobreza desde el dataframe completo
df_pobreza = df[
    (df["nombre_indicador"] == "poblacion_situacion_pobreza") &
    (df["region_mx"] == region_seleccionada)
]

# Informalidad total general en la región
df_informal = df_empleo[df_empleo["nombre_indicador"] == "poblacion_ocupada_sect_informal"]

# Unir ambas series por año
df_comparacion = pd.merge(
    df_informal[["fecha", "valor"]],
    df_pobreza[["fecha", "valor"]],
    on="fecha",
    suffixes=("_informal", "_pobreza")
)

if df_comparacion.empty:
    st.warning("No hay datos suficientes para comparar informalidad y pobreza en esta región.")
else:
    fig_scatter = px.scatter(
        df_comparacion,
        x="valor_informal",
        y="valor_pobreza",
        title=f"Correlación: Informalidad vs Pobreza — {region_seleccionada}",
        labels={
            "valor_informal": "Empleo Informal (%)",
            "valor_pobreza": "Pobreza (%)"
        },
        trendline="ols",
        height=450
    )

    fig_scatter.update_traces(textposition="top center")
    st.plotly_chart(fig_scatter, width='stretch')

# Gráfica Informalidad por Género
st.subheader("📊 Comparación de Informalidad por Género")

# Filtrar únicamente los indicadores de género
df_genero = df_empleo[df_empleo["nombre_indicador"].isin([
    "mujeres_ocupadas_sect_informal",
    "hombres_ocupados_sect_informal"
])]

if df_genero.empty:
    st.warning("No hay datos de informalidad por género para esta región.")
else:
    # Promedio por indicador para evitar valores repetidos por año
    df_genero_prom = df_genero.groupby(["nombre_indicador"])["valor"].mean().reset_index()

    fig_genero = px.bar(
        df_genero_prom,
        x="nombre_indicador",
        y="valor",
        color="nombre_indicador",
        title=f"Informalidad por Género — {region_seleccionada}",
        labels={
            "valor": "Porcentaje",
            "nombre_indicador": "Género"
        },
        height=450
    )

    fig_genero.update_layout(xaxis_tickangle=-10)
    st.plotly_chart(fig_genero, width='stretch')

st.markdown("---")
# ☆*: .｡. o .｡.:*☆ Pie de Página ☆*: .｡. o .｡.:*☆
st.markdown("""
<div style='text-align: center'>
    <p><strong>Reducción de las Desigualdades Económicas en México</strong></p>
    <p>Datos fuente: INEGI | Actualización: Trimestral-Anual-Bienal</p>
    <p>Desarrollado con Streamlit • Python • SQL Server</p>
</div>
""", unsafe_allow_html=True)