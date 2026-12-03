import streamlit as st
import pandas as pd
import plotly.express as px
import warnings
warnings.filterwarnings("ignore")

# ☆*: .｡. o .｡.:*☆ ☆*: .｡. o .｡.:*☆
#   DASHBOARD 3: Comparativa
# ☆*: .｡. o .｡.:*☆ ☆*: .｡. o .｡.:*☆

st.set_page_config(page_title="Evolución Temporal", layout="wide")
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
    width=150
)
st.sidebar.title("Menú de Navegación")
st.sidebar.page_link("app.py", label="🏠 Bienvenida")
st.sidebar.page_link("pages/1_pobreza_y_carencias.py", label="📉 Pobreza y Carencias")
st.sidebar.page_link("pages/2_informalidad_y_genero.py", label="👥 Informalidad y Género")
st.sidebar.page_link("pages/3_evolucion_temporal.py", label="📈 Evolución Temporal")

# Función para cargar los datos
@st.cache_data
def cargar_datos():
    df = pd.read_csv("data/desigualdades_economicas.csv")

    df["id_geo"] = df["id_geo"].astype(str).str.zfill(2)
    df["id_indicador"] = df["id_indicador"].astype(int)
    df["fecha"] = df["fecha"].astype(str).str[:4].astype(int)
    df["valor"] = pd.to_numeric(df["valor"], errors="coerce")

    return df

df = cargar_datos()

st.header("📈 Dashboard 3: Evolución Temporal de Indicadores Clave")

st.markdown("Seleccione un estado y los indicadores para visualizar cómo han evolucionado en el tiempo.")

# Filtros
st.sidebar.markdown("---")
st.sidebar.subheader("🔍 Filtros del Dashboard")

# Estado / Región
regiones = sorted(df["region_mx"].unique())
estado_seleccionado = st.sidebar.selectbox("Selecciona un estado:", regiones)

# Indicadores (todos disponibles)
indicadores = sorted(df["nombre_indicador"].unique())
indicadores_seleccionados = st.sidebar.multiselect(
    "Selecciona indicadores a comparar:",
    options=indicadores,
    default=["poblacion_situacion_pobreza", "poblacion_ocupada_sect_informal"]
)

# Filtrar datos
df_temp = df[
    (df["region_mx"] == estado_seleccionado) &
    (df["nombre_indicador"].isin(indicadores_seleccionados))
]

if df_temp.empty:
    st.warning("No hay datos disponibles para los filtros seleccionados.")
    st.stop()

# Gráfico de Líneas
st.subheader(f"📊 Evolución Temporal en {estado_seleccionado}")

fig_line = px.line(
    df_temp,
    x="fecha",
    y="valor",
    color="nombre_indicador",
    markers=True,
    title=f"Evolución de Indicadores en {estado_seleccionado}",
    labels={
        "fecha": "Año",
        "valor": "Valor",
        "nombre_indicador": "Indicador"
    },
    height=450
)

st.plotly_chart(fig_line, width='stretch')

# Tabla de Datos
with st.expander("📋 Ver datos detallados"):
    tabla = df_temp.pivot_table(
        index="fecha",
        columns="nombre_indicador",
        values="valor"
    )
    st.dataframe(tabla.style.format("{:.2f}"), width='stretch')

# Resumen Estadístico
st.markdown("---")
st.subheader("📌 Resumen Estadístico")

col1, col2, col3 = st.columns(3)

with col1:
    st.metric("Total de Observaciones", len(df_temp))

with col2:
    st.metric("Promedio General", f"{df_temp['valor'].mean():,.2f}")

with col3:
    st.metric("Indicadores Seleccionados", len(indicadores_seleccionados))

st.markdown("---")
# ☆*: .｡. o .｡.:*☆ Pie de Página ☆*: .｡. o .｡.:*☆
st.markdown("""
<div style='text-align: center'>
    <p><strong>Reducción de las Desigualdades Económicas en México</strong></p>
    <p>Datos fuente: INEGI | Actualización: Trimestral-Anual-Bienal</p>
    <p>Desarrollado con Streamlit • Python • SQL Server</p>
</div>
""", unsafe_allow_html=True)