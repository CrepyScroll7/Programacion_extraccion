import streamlit as st
import pandas as pd
import plotly.express as px
import warnings
import plotly.graph_objects as go
warnings.filterwarnings("ignore")

# ☆*: .｡. o .｡.:*☆ ☆*: .｡. o .｡.:*☆
# DASHBOARD 1: Pobreza
# ☆*: .｡. o .｡.:*☆ ☆*: .｡. o .｡.:*☆

st.set_page_config(page_title="Pobreza y Carencias",layout="wide")
st.session_state["hide_pages"] = True

#Ocultar menu predeterminado de Streamlit
hide_default_format = """
<style>
[data-testid="stSidebarNav"] {display: none;}
</style>
"""
st.markdown(hide_default_format, unsafe_allow_html=True)
#Menú lateral izquierdo personalizado
st.sidebar.image(
    "https://flagcdn.com/w320/mx.png",
    width=150)
st.sidebar.title("Menú de Navegación")
st.sidebar.page_link("app.py", label="🏠 Bienvenida")
st.sidebar.page_link("pages/1_pobreza_y_carencias.py", label="📉 Pobreza y Carencias")
st.sidebar.page_link("pages/2_informalidad_y_genero.py", label="👥 Informalidad y Género")
st.sidebar.page_link("pages/3_evolucion_temporal.py", label="📈 Evolución Temporal")


#Función para cargar los datos
@st.cache_data
def cargar_datos():
    df = pd.read_csv("data/desigualdades_economicas.csv")

    # Normalizar columnas
    df["id_geo"] = df["id_geo"].astype(str).str.zfill(2)
    df["id_indicador"] = df["id_indicador"].astype(int)
    df["fecha"] = df["fecha"].astype(str).str[:4].astype(int)

    df["valor"] = pd.to_numeric(df["valor"], errors="coerce")

    return df

df =cargar_datos()

# Título principal del dashboard
st.header("📉 Dashboard 1: Indicadores de Pobreza y Carencias Sociales")

st.sidebar.markdown("---")
st.sidebar.subheader("🔍 Filtros del Dashboard")

# Año
años_disponibles = sorted(df["fecha"].dropna().unique(), reverse=True)

# Región
regiones_disponibles = sorted(df["region_mx"].unique())
region_seleccionada = st.sidebar.selectbox("Selecciona la región:", regiones_disponibles)


# Filtrar indicadores de pobreza
indicadores_pobreza = [
        'poblacion_situacion_pobreza',
        'poblacion_sit_pobreza_extre',
        'tt_personas_carencia_alimenticia',
        'tt_personas_carencia_vivienda',
        'tt_personas_sin_servicios_salud'
]

df_pobreza = df[df["nombre_indicador"].isin(indicadores_pobreza)]

#Información adicional:
st.markdown("---")
st.subheader("📝 Información sobre los Indicadores")

col_info1, col_info2, col_info3 = st.columns(3)

with col_info1:
    st.markdown("""
    **Población en situación de pobreza:**
    Porcentaje de población cuyo ingreso es insuficiente para adquirir los bienes y servicios que requiere para satisfacer sus necesidades.
    """)

with col_info2:
    st.markdown("""
    **Población en pobreza extrema:**
    Porcentaje de población con un ingreso tan bajo que, aun si lo dedicase por completo a la adquisición de alimentos, no podría adquirir los nutrientes necesarios.
    """)

with col_info3:
    st.markdown("""
    **Carencias sociales:**
    Indicadores que miden las privaciones en acceso a alimentación, vivienda, servicios de salud y otros derechos sociales básicos.
    """)

# *:･ﾟ✧*★,°*:.☆$:*.°★* 。GRÁFICO DE BARRAS *:･ﾟ✧*★,°*:.☆$:*.°★* 。
fig1 = px.bar(
    df_pobreza[df_pobreza["region_mx"] == region_seleccionada],
    x="nombre_indicador",
    y="valor",
    color="fecha",
    title=f"📊 Indicadores de Pobreza en {region_seleccionada}",
    labels={
        "valor": "Valor",
        "nombre_indicador": "Indicador",
        "fecha": "Año"
    },
    hover_data={
        "region_mx": True,
        "fecha": True,
        "valor": ":.2f"
    },
    height=500
)
fig1.update_layout(xaxis_tickangle=-45)
st.plotly_chart(fig1, width="stretch")

st.markdown("""
        ### ¿Qué estados presentan los niveles más altos de pobreza? 

        - Estados del sur (**Chiapas, Guerrero, Oaxaca**) presentan niveles muy altos de pobreza y pobreza extrema.
        - Estados centrales con alta población (**Estado de México, Puebla, Ciudad de México**) tienen grandes números absolutos de personas en pobreza debido a su tamaño poblacional.
        - Estados del norte generalmente muestran menores niveles de pobreza en términos **porcentuales**.
        """)

# *★,°*:.☆Título 2da parte /$:*.°★* 。
st.header("🔍 ¿Qué tipo de carencias sociales predominan en cada región?")
st.markdown("**Análisis comparativo de carencias sociales por región - Todos los años disponibles**")

# Filtrar indicadores de carencias sociales
indicadores_carencias = [
    'tt_personas_carencia_alimenticia',
    'tt_personas_carencia_vivienda',
    'tt_personas_sin_servicios_salud',
    'tt_personas_sin_seguridad_social',
    'tt_personas_carencia_educacion',
    'tt_personas_carencia_servicios_basicos'
]

df_carencias = df[df["nombre_indicador"].isin(indicadores_carencias)].copy()

nombres_cortos = {
    'tt_personas_carencia_alimenticia': 'Alimentación',
    'tt_personas_carencia_vivienda': 'Vivienda',
    'tt_personas_sin_servicios_salud': 'Salud',
    'tt_personas_sin_seguridad_social': 'Seguridad Social',
    'tt_personas_carencia_educacion': 'Educación',
    'tt_personas_carencia_servicios_basicos': 'Servicios Básicos'
}

df_carencias['nombre_corto'] = df_carencias['nombre_indicador'].map(nombres_cortos)

# Sidebar filtro de región
st.sidebar.markdown("---")
st.sidebar.subheader("🔍 Filtros")
regiones_disponibles = sorted(df_carencias["region_mx"].unique())
region_seleccionada = st.sidebar.selectbox("Selecciona una región para análisis detallado:", regiones_disponibles)

# Resumen por región (promedio de todos los años)
st.markdown("---")
st.subheader("📊 Panorama General: Carencias Predominantes por Región")

# Calcular promedio por región y tipo de carencia
df_promedio = df_carencias.groupby(['region_mx', 'nombre_corto'])['valor'].mean().reset_index()
df_promedio = df_promedio.sort_values(['region_mx', 'valor'], ascending=[True, False])

# *:･ﾟ✧*★,°*:.☆$:*.°★* 。 GRÁFICO DE BARRAS AGRUPADAS *:･ﾟ✧*★,°*:.☆$:*.°★* 。
fig1 = px.bar(
    df_promedio,
    x='region_mx',
    y='valor',
    color='nombre_corto',
    title='Comparación de Carencias Sociales por Región (Promedio Histórico)',
    labels={
        'valor': 'Número de Personas (promedio)',
        'region_mx': 'Región',
        'nombre_corto': 'Tipo de Carencia'
    },
    barmode='group',
    height=600,
    color_discrete_sequence=px.colors.qualitative.Set2
)
fig1.update_layout(
    xaxis_tickangle=-45,
    legend=dict(
        orientation="v",
        yanchor="top",
        y=1,
        xanchor="left",
        x=1.02
    ),
    hovermode='x unified'
)
st.plotly_chart(fig1, use_container_width=True)

# *:･ﾟ✧*★,°*:.☆$:*.°★* 。MAPA DE CALOR *:･ﾟ✧*★,°*:.☆$:*.°★* 。
st.markdown("---")
st.subheader("🌡️ Mapa de Calor: Intensidad de Carencias por Región")

# Matriz para heatmap
df_pivot = df_promedio.pivot(index='nombre_corto', columns='region_mx', values='valor')

fig2 = go.Figure(data=go.Heatmap(
    z=df_pivot.values,
    x=df_pivot.columns,
    y=df_pivot.index,
    colorscale='Reds',
    text=df_pivot.values,
    texttemplate='%{text:.0f}',
    textfont={"size": 10},
    colorbar=dict(title="Personas")
))

fig2.update_layout(
    title='Intensidad de Cada Tipo de Carencia por Región',
    xaxis_title='Región',
    yaxis_title='Tipo de Carencia',
    height=500,
    xaxis_tickangle=-45
)
st.plotly_chart(fig2, use_container_width=True)

# *:･ﾟ✧*★,°*:.☆$:*.°★* 。GRÁFICA DE PASTEL & DE BARRAS *:･ﾟ✧*★,°*:.☆$:*.°★* 。
st.markdown("---")
st.subheader(f"🎯 Análisis Detallado: {region_seleccionada}")

col1, col2 = st.columns(2)

with col1:
    # Gráfico de pastel - distribución de carencias
    df_region = df_promedio[df_promedio['region_mx'] == region_seleccionada]

    fig3 = px.pie(
        df_region,
        values='valor',
        names='nombre_corto',
        title=f'Distribución de Carencias en {region_seleccionada}',
        height=400,
        color_discrete_sequence=px.colors.qualitative.Pastel
    )
    fig3.update_traces(textposition='inside', textinfo='percent+label')
    st.plotly_chart(fig3, use_container_width=True)

with col2:
    # Ranking de carencias para la región
    df_region_sorted = df_region.sort_values('valor', ascending=True)

    fig4 = px.bar(
        df_region_sorted,
        x='valor',
        y='nombre_corto',
        orientation='h',
        title=f'Ranking de Carencias en {region_seleccionada}',
        labels={'valor': 'Número de Personas', 'nombre_corto': 'Tipo de Carencia'},
        height=400,
        color='valor',
        color_continuous_scale='Oranges'
    )
    fig4.update_layout(showlegend=False)
    st.plotly_chart(fig4, use_container_width=True)

# *:･ﾟ✧*★,°*:.☆$:*.°★* 。 GRÁFICO DE BARRAS VERTICAL *:･ﾟ✧*★,°*:.☆$:*.°★* 。
st.markdown("---")
st.subheader("🏆 Top 5 Regiones con Mayor Afectación por Tipo de Carencia")

# Crear tabs para cada tipo de carencia
tabs = st.tabs(list(nombres_cortos.values()))

for idx, (indicador_original, nombre_corto) in enumerate(nombres_cortos.items()):
    with tabs[idx]:
        df_top5 = df_promedio[df_promedio['nombre_corto'] == nombre_corto].nlargest(5, 'valor')

        fig_top = px.bar(
            df_top5,
            x='valor',
            y='region_mx',
            orientation='h',
            title=f'Top 5 Regiones con Mayor Carencia en {nombre_corto}',
            labels={'valor': 'Número de Personas (promedio)', 'region_mx': 'Región'},
            color='valor',
            color_continuous_scale='Reds',
            height=350
        )
        fig_top.update_layout(showlegend=False, yaxis={'categoryorder': 'total ascending'})
        st.plotly_chart(fig_top, use_container_width=True)

# *:･ﾟ✧*★,°*:.☆$:*.°★* 。RESUMEN *:･ﾟ✧*★,°*:.☆$:*.°★* 。
st.markdown("---")
st.subheader("💡 Hallazgos Clave")

# Carencia predominante por región
carencia_predominante = df_promedio.loc[df_promedio.groupby('region_mx')['valor'].idxmax()]

col_insight1, col_insight2 = st.columns(2)

with col_insight1:
    st.markdown("### 🔴 Carencias Más Críticas por Región")
    for _, row in carencia_predominante.iterrows():
        st.markdown(f"- **{row['region_mx']}**: {row['nombre_corto']} ({row['valor']:,.0f} personas)")

with col_insight2:
    st.markdown("### 📌 Observaciones Generales")

    # La carencia más común en general
    carencia_total = df_promedio.groupby('nombre_corto')['valor'].sum().sort_values(ascending=False)

    st.markdown(f"""
    - **Carencia más extendida nacionalmente**: {carencia_total.index[0]}
    - **Regiones con mayor vulnerabilidad**: {', '.join(df_promedio.groupby('region_mx')['valor'].sum().nlargest(3).index.tolist())}
    - **Patrón identificado**: Las carencias de Seguridad Social y Servicios de Salud suelen ser las más prevalentes en la mayoría de las regiones
    - **Disparidad regional**: Existe una clara diferencia entre estados del norte y sur del país en términos de magnitud de carencias
    """)

# ☆*: .｡. o .｡.:*☆ Pie de Página ☆*: .｡. o .｡.:*☆
st.write("---")
st.markdown("""
<div style='text-align: center'>
    <p><strong>Reducción de las Desigualdades Económicas en México</strong></p>
    <p>Datos fuente: INEGI | Actualización: Trimestral-Anual-Bienal</p>
    <p>Desarrollado con Streamlit • Python • SQL Server</p>
</div>
""", unsafe_allow_html=True)
