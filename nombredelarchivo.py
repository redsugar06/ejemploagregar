import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px

# 1. Configuración de la página
st.set_page_config(page_title="Mi Dashboard Pro", layout="wide")

# 2. Generación de datos de ejemplo (Simulación)
def load_data():
    df = pd.DataFrame({
        'Fecha': pd.date_range(start='2026-01-01', periods=100),
        'Ventas': np.random.randint(100, 500, size=100),
        'Producto': np.random.choice(['A', 'B', 'C'], size=100),
        'Region': np.random.choice(['Norte', 'Sur', 'Este', 'Oeste'], size=100)
    })
    return df

df = load_data()

# 3. Barra lateral (Sidebar) para filtros
st.sidebar.header("Filtros")
region_seleccionada = st.sidebar.multiselect(
    "Selecciona la Región:",
    options=df["Region"].unique(),
    default=df["Region"].unique()
)

df_filtrado = df[df["Region"].isin(region_seleccionada)]

# 4. Título y Métricas Principales
st.title("📊 Análisis de Ventas 2026")
st.markdown("---")

col1, col2, col3 = st.columns(3)
col1.metric("Ventas Totales", f"${df_filtrado['Ventas'].sum():,}")
col2.metric("Promedio por Transacción", f"${df_filtrado['Ventas'].mean():.2f}")
col3.metric("Nº Registros", len(df_filtrado))

# 5. Gráficos Interactivos
st.markdown("### Tendencia de Ventas y Distribución")
c1, c2 = st.columns(2)

with c1:
    fig_linea = px.line(df_filtrado, x='Fecha', y='Ventas', title='Ventas en el Tiempo', color='Producto')
    st.plotly_chart(fig_linea, use_container_width=True)

with c2:
    fig_barras = px.bar(df_filtrado, x='Producto', y='Ventas', color='Region', title='Ventas por Producto')
    st.plotly_chart(fig_barras, use_container_width=True)

# 6. Tabla de datos
with st.expander("Ver base de datos completa"):
    st.dataframe(df_filtrado)
