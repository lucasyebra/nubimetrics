import streamlit as st
import pandas as pd
import plotly.graph_objects as go
import plotly.express as px 
import numpy as np

# -----------------------------------------------------------------------------
# 1. CONFIGURACIÓN VISUAL
# -----------------------------------------------------------------------------
st.set_page_config(
    page_title="Nubimetrics | Board Deck", 
    layout="wide", 
    page_icon="🦅",
    initial_sidebar_state="collapsed"
)

st.markdown("""
<style>
    /* 1. AUMENTAR FUENTES */
    html, body, [class*="css"] {
        font-family: 'Helvetica Neue', sans-serif;
    }
    
    /* 2. TARJETAS DE MÉTRICAS (KPIs) */
    div[data-testid="stMetric"] {
        background-color: #ffffff;
        padding: 20px;
        border-radius: 12px;
        box-shadow: 0 4px 10px rgba(0,0,0,0.08);
        border: 1px solid #e9ecef;
        text-align: center;
    }
    
    /* Título de la métrica (Label) */
    div[data-testid="stMetricLabel"] {
        font-size: 18px !important;
        font-weight: 600;
        color: #7f8c8d;
    }
    
    /* Valor de la métrica (Número) */
    div[data-testid="stMetricValue"] {
        font-size: 36px !important;
        font-weight: 800;
        color: #2c3e50;
    }
    
    /* 3. PESTAÑAS (TABS) */
    .stTabs [data-baseweb="tab-list"] {
        gap: 15px;
    }
    .stTabs [data-baseweb="tab"] {
        height: 60px;
        padding: 0 30px;
        font-size: 20px !important;
        font-weight: 600;
        background-color: white;
        border-radius: 8px;
        box-shadow: 0 2px 5px rgba(0,0,0,0.05);
    }
    .stTabs [aria-selected="true"] {
        background-color: #2c3e50;
        color: white;
    }
    
    /* 4. FONDO LIMPIO */
    .stApp { background-color: #f4f7f6; }
    
</style>
""", unsafe_allow_html=True)

# -----------------------------------------------------------------------------
# 2. DATOS INVENTADOS (Backend)
# -----------------------------------------------------------------------------

def generar_cohortes_limpias():
    # Matriz triangular
    data = [
        [100, 98, 97, 96, 95, 94], # Ene
        [100, 97, 96, 95, 94, None], # Feb
        [100, 99, 98, 97, None, None], # Mar
        [100, 96, 95, None, None, None], # Abr
        [100, 98, None, None, None, None], # May
        [100, None, None, None, None, None], # Jun
    ]
    
    # Texto
    text_display = []
    for row in data:
        text_row = []
        for val in row:
            text_row.append(f"{val}%" if val is not None else "")
        text_display.append(text_row)
        
    meses = ['Enero', 'Febrero', 'Marzo', 'Abril', 'Mayo', 'Junio']
    cols = ['M0 (Inicio)', 'M1', 'M2', 'M3', 'M4', 'M5']
    return meses, cols, data, text_display

# Datos Scale-Up
df = pd.DataFrame({
    'Mes': ['Ene', 'Feb', 'Mar', 'Abr', 'May', 'Jun'],
    'Revenue': [620000, 645000, 680000, 710000, 735000, 780000],
    'Budget': [620000, 650000, 700000, 720000, 750000, 800000],
    'OpEx': [580000, 590000, 600000, 610000, 620000, 630000],
    'Cash': [3500000, 3540000, 3620000, 3720000, 3835000, 3985000],
})
df['EBITDA'] = df['Revenue'] - df['OpEx']
lm = df.iloc[-1]


def estilo_grafico(fig, titulo=""):
    fig.update_layout(
        title={'text': titulo, 'font': {'size': 24, 'color': '#2c3e50'}},
        font=dict(size=16),
        paper_bgcolor='rgba(0,0,0,0)',
        plot_bgcolor='rgba(0,0,0,0)',
        hovermode="x unified",
        margin=dict(t=40, b=20),
        legend=dict(orientation="h", y=-0.2, font=dict(size=16))
    )
    return fig

# -----------------------------------------------------------------------------
# 3. INTERFAZ DE USUARIO
# -----------------------------------------------------------------------------

# -----------------------------------------------------------------------------
# HEADER
# -----------------------------------------------------------------------------

st.markdown("""
<style>
    /* logo */
    img[src*="logonubi.png"] {
        border-radius: 15px;
        box-shadow: 0 4px 6px rgba(0,0,0,0.3);
        margin-top: 10px;
    }
    
    /* Sello de Confidencialidad */
    .confidential-badge {
        text-align: center; /* Centrado en su propia caja */
        border: 2px solid #e74c3c; /* Borde más grueso */
        background-color: #fff5f5; 
        color: #c0392b; 
        padding: 8px 15px; /* Más relleno */
        border-radius: 8px; /* Menos redondeado, más "etiqueta" */
        font-size: 14px; /* Letra más grande */
        font-weight: 700;
        letter-spacing: 1px; /* Letras separadas estilo sello */
        box-shadow: 0 2px 5px rgba(0,0,0,0.1);
        display: inline-block;
        white-space: nowrap; /* Evita que se rompa en dos líneas */
    }
</style>
""", unsafe_allow_html=True)

c_logo, c_title, c_badge = st.columns([1.5, 6.5, 2], gap="medium", vertical_alignment="center")

with c_logo:
    st.image("logonubi.png", use_container_width=True)

with c_title:
    st.markdown("""
        <h1 style='margin-bottom: 0px; padding-top: 0px;'>Executive Performance Board</h1>
        <h3 style='margin-top: 0px; color: #555;'>Nubimetrics | Reporte Estratégico Junio 2025</h3>
    """, unsafe_allow_html=True)

with c_badge:
    # estilo de "Sello"
    st.markdown("""
        <div style="text-align: right;">
            <div class="confidential-badge">
                🔒 CONFIDENTIAL<br>Internal Use Only
            </div>
        </div>
    """, unsafe_allow_html=True)

st.markdown("---")

# PESTAÑAS
tab1, tab2, tab3, tab4 = st.tabs(["🌎 Visión Global", "👥 Cohortes & Churn", "💰 Financiero", "🚀 Marketing ROI"])

# --- TAB 1: VISIÓN GLOBAL ---
with tab1:
    
    col1, col2, col3, col4 = st.columns(4)
    
    col1.metric("ARR Proyectado", f"${(lm['Revenue']*12)/1e6:.1f}M", "+5.2%", help="Annual Recurring Revenue: Proyección anual de ingresos basada en la facturación del último mes (MRR x 12).")
    col2.metric("EBITDA Mes", f"${lm['EBITDA']/1000:.0f}k", "Rentable", help="Ganancia operativa antes de intereses e impuestos. Calculado como: Ingresos Totales - Gastos Operativos.")
    col3.metric("Caja (Bancos)", f"${lm['Cash']/1e6:.1f}M", "Sólida", help="Liquidez total disponible en cuentas bancarias al cierre de Junio 2025.")
    col4.metric("Runway", "24 Meses", "∞", help="Tiempo de vida estimado de la empresa. El símbolo '∞' indica que la empresa ya es rentable y no está 'quemando' ahorros.")

    st.markdown("<br>", unsafe_allow_html=True)

    # Gráficos
    c_chart, c_kpi = st.columns([2, 1])
    
    with c_chart:
        fig = go.Figure()
        
        # 1. Presupuesto
        fig.add_trace(go.Scatter(
            x=df['Mes'], y=df['Budget'], name='Presupuesto',
            line=dict(color='#95a5a6', width=2, dash='dash'), # Gris punteado
            fill='tozeroy', fillcolor='rgba(189, 195, 199, 0.2)' # Relleno muy suave
        ))
        
        # 2. Real
        fig.add_trace(go.Scatter(
            x=df['Mes'], y=df['Revenue'], name='Real (Facturación)',
            line=dict(color='#2c3e50', width=5), mode='lines+markers'
        ))
        
        
        min_y = min(df['Revenue'].min(), df['Budget'].min()) * 0.9 
        
        fig_custom = estilo_grafico(fig, "Facturación Real vs Presupuesto")
        fig_custom.update_yaxes(range=[min_y, None]) 
        
        st.plotly_chart(fig_custom, use_container_width=True)

    with c_kpi:
        # Cálculo del cumplimiento
        cumplimiento = (lm['Revenue'] / lm['Budget']) * 100
        
        fig_gauge = go.Figure(go.Indicator(
            mode = "gauge+number",
            value = cumplimiento,
            title = {'text': "% Cumplimiento Objetivos", 'font': {'size': 20}},
            number = {'suffix': "%", 'font': {'size': 50}},
            gauge = {
                'axis': {'range': [None, 120]},
                'bar': {'color': "#27ae60" if cumplimiento >= 95 else "#f1c40f"}, # Verde si >95%, sino Amarillo
                'steps': [{'range': [0, 100], 'color': "#f8f9fa"}],
                'threshold': {'line': {'color': "red", 'width': 4}, 'thickness': 0.75, 'value': 100}
            }
        ))
        fig_gauge.update_layout(height=350, margin=dict(t=30, b=0))
        st.plotly_chart(fig_gauge, use_container_width=True)
        
        # NOTA AL PIE
        st.caption(f"📝 **Nota:** Representa la facturación real de Junio (\${lm['Revenue']:,.0f}) dividida por la meta establecida en el Budget (\${lm['Budget']:,.0f}).")

# --- TAB 2: COHORTES ---
with tab2:
    st.subheader("Mapa de Retención de Clientes (Net Revenue Retention)")
    
    y_labels, x_labels, z_data, text_data = generar_cohortes_limpias()
    
    fig_cohort = go.Figure(data=go.Heatmap(
        z=z_data,
        x=x_labels,
        y=y_labels,
        text=text_data,
        texttemplate="%{text}",
        textfont={"size": 18},
        colorscale='Blues',
        showscale=False,
        xgap=4, ygap=4
    ))
    
    fig_cohort.update_layout(
        height=700,
        font=dict(size=14),
        yaxis_autorange='reversed',
        plot_bgcolor='rgba(0,0,0,0)',
        xaxis=dict(side="top")
    )
    
    st.plotly_chart(fig_cohort, use_container_width=True)
    
    st.info("💡 Las cohortes de 2025 muestran una mejora en retención a partir del Mes 3.")

# --- TAB 3: FINANCIERO ---
with tab3:
    st.subheader("Estado de Resultados (P&L)")
    
    fin_df = df[['Mes', 'Revenue', 'OpEx', 'EBITDA']].copy()
    
    st.dataframe(
        fin_df.style.format({
            'Revenue': '${:,.0f}', 
            'OpEx': '${:,.0f}', 
            'EBITDA': '${:,.0f}'
        }).background_gradient(cmap='Greens', subset=['EBITDA']),
        use_container_width=True,
        hide_index=True,
        #height=500
    )
    
    csv = fin_df.to_csv().encode('utf-8')
    st.download_button(
        "📥 Descargar Excel para Auditoría",
        csv,
        "nubimetrics_financials.csv",
        "text/csv",
        use_container_width=True
    )

# --- TAB 4: MARKETING ROI + SUPUESTOS ---
with tab4:
    st.header("🤖 Simulador de ROI (HubSpot + Ads)")
    st.markdown("##### Optimización de Presupuesto basada en Atribución")
    
    c_inputs, c_results = st.columns([1, 2])
    
    with c_inputs:
        with st.container(border=True):
            st.subheader("Inversión ($)")
            
            google = st.slider(
                "Google Ads", 0, 100000, 45000, step=5000, 
                help="Presupuesto mensual asignado a campañas de Búsqueda y Display en Google."
            )
            
            meta = st.slider(
                "Meta (FB/IG)", 0, 100000, 25000, step=5000,
                help="Presupuesto mensual asignado a Facebook e Instagram Ads."
            )
            
            hubspot = 2500
            
            st.subheader("Eficiencia (CAC)")
            
            cac_g = st.number_input(
                "CAC Google", value=280,
                help="Costo de Adquisición de Cliente (CAC) histórico promedio para el canal Google."
            )
            
            cac_m = st.number_input(
                "CAC Meta", value=150,
                help="Costo de Adquisición de Cliente (CAC) histórico promedio para el canal Meta."
            )
            
            arpu = st.number_input(
                "ARPU Promedio", value=60,
                help="Average Revenue Per User: Ingreso mensual promedio que paga un cliente nuevo."
            )

    with c_results:
        # Variables de Supuestos
        TASA_CIERRE = 0.12 # 12%
        LTV_MESES = 12     # 1 Año
        
        # Cálculos
        leads = (google / (cac_g*0.1)) + (meta / (cac_m*0.1))
        new_rev = leads * TASA_CIERRE * arpu 
        spend = google + meta + hubspot
        roi = (new_rev * LTV_MESES) / spend
        
        k1, k2, k3 = st.columns(3)
        k1.metric(
            "Gasto Total", 
            f"${spend:,.0f}", 
            help="Suma de presupuestos de Ads + Licencia fija de HubSpot ($2,500)."
        )
        
        k2.metric(
            "Nuevo MRR", 
            f"${new_rev:,.0f}", 
            help=f"Ingreso mensual recurrente nuevo estimado.\n\n⚠️ SUPUESTO: Basado en una Tasa de Cierre (Lead -> Cliente) constante del {TASA_CIERRE*100}%."
        )
        
        k3.metric(
            "ROI Anual", 
            f"{roi:.1f}x", 
            delta="Positivo" if roi > 3 else "Bajo",
            help=f"Retorno sobre la Inversión.\n\n⚠️ SUPUESTO: Proyección de LTV a {LTV_MESES} meses."
        )
        
        months = list(range(1, 13))
        accum = [new_rev * m for m in months]
        
        fig_roi = px.area(x=months, y=accum, title="Retorno Acumulado a 12 Meses")
        fig_roi.update_traces(line_color='#27ae60', fillcolor='rgba(39, 174, 96, 0.3)')
        st.plotly_chart(estilo_grafico(fig_roi, "Proyección de Retorno de Inversión"), use_container_width=True)
        
        # NOTA AL PIE
        st.warning(f"📝 **Nota de Supuestos del Modelo:** Los cálculos asumen una Tasa de Conversión del **{TASA_CIERRE*100}%** y una retención (LTV) de **{LTV_MESES} meses**.")