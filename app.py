# app.py - Versión Final Corregida

import streamlit as st
import pandas as pd
import numpy as np
import plotly.graph_objects as go
from plotly.subplots import make_subplots
from datetime import datetime

# --- CONFIGURACIÓN DE PÁGINA ---
st.set_page_config(
    page_title="Teoría de Juegos - El Clásico Paceño",
    page_icon="⚽",
    layout="wide",
    initial_sidebar_state="expanded"
)

# --- INICIALIZACIÓN ---
if 'historial' not in st.session_state:
    st.session_state.historial = []
if 'escenario_actual' not in st.session_state:
    st.session_state.escenario_actual = "Clásico (1, 6, 15, 0)"

# --- CSS PERSONALIZADO ---
st.markdown("""
<style>
    .main-title {
        font-size: 2.8rem;
        font-weight: 800;
        text-align: center;
        background: linear-gradient(90deg, #1a237e, #0d47a1, #1a237e);
        background-size: 200% 200%;
        animation: gradient 3s ease infinite;
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        padding: 1rem 0;
    }
    
    @keyframes gradient {
        0% { background-position: 0% 50%; }
        50% { background-position: 100% 50%; }
        100% { background-position: 0% 50%; }
    }
    
    .sub-title {
        text-align: center;
        font-size: 1.1rem;
        color: #666;
        margin-bottom: 2rem;
    }
    
    .result-card {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        padding: 1.5rem;
        border-radius: 1rem;
        color: white;
        text-align: center;
        box-shadow: 0 4px 15px rgba(0,0,0,0.2);
        transition: transform 0.3s ease;
    }
    
    .result-card:hover {
        transform: translateY(-5px);
    }
    
    .result-card-success {
        background: linear-gradient(135deg, #00b09b 0%, #96c93d 100%);
        padding: 1.5rem;
        border-radius: 1rem;
        color: white;
        text-align: center;
        box-shadow: 0 4px 15px rgba(0,0,0,0.2);
        transition: transform 0.3s ease;
    }
    
    .result-card-success:hover {
        transform: translateY(-5px);
    }
    
    .result-card-warning {
        background: linear-gradient(135deg, #f093fb 0%, #f5576c 100%);
        padding: 1.5rem;
        border-radius: 1rem;
        color: white;
        text-align: center;
        box-shadow: 0 4px 15px rgba(0,0,0,0.2);
        transition: transform 0.3s ease;
    }
    
    .result-card-warning:hover {
        transform: translateY(-5px);
    }
    
    .result-card-info {
        background: linear-gradient(135deg, #4facfe 0%, #00f2fe 100%);
        padding: 1.5rem;
        border-radius: 1rem;
        color: white;
        text-align: center;
        box-shadow: 0 4px 15px rgba(0,0,0,0.2);
        transition: transform 0.3s ease;
    }
    
    .result-card-info:hover {
        transform: translateY(-5px);
    }
    
    .team-bolivar {
        background: linear-gradient(135deg, #1a237e, #283593);
        padding: 0.75rem 1.5rem;
        border-radius: 0.5rem;
        color: white;
        text-align: center;
        font-weight: bold;
        font-size: 1.1rem;
        box-shadow: 0 2px 10px rgba(26, 35, 126, 0.3);
    }
    
    .team-strongest {
        background: linear-gradient(135deg, #b71c1c, #c62828);
        padding: 0.75rem 1.5rem;
        border-radius: 0.5rem;
        color: white;
        text-align: center;
        font-weight: bold;
        font-size: 1.1rem;
        box-shadow: 0 2px 10px rgba(183, 28, 28, 0.3);
    }
    
    .stProgress > div > div {
        background: linear-gradient(90deg, #667eea, #764ba2) !important;
        border-radius: 10px !important;
    }
    
    @keyframes fadeInUp {
        from {
            opacity: 0;
            transform: translateY(30px);
        }
        to {
            opacity: 1;
            transform: translateY(0);
        }
    }
    
    .fade-in {
        animation: fadeInUp 0.6s ease-out;
    }
</style>
""", unsafe_allow_html=True)

# --- SIDEBAR ---
with st.sidebar:
    st.markdown("### ⚙️ Configuración")
    st.markdown("---")
    
    st.markdown("#### 📋 Escenarios Predefinidos")
    
    escenarios = {
        "Clásico (1, 6, 15, 0)": (1.0, 6.0, 15.0, 0.0),
        "Ataque por Centro Dominante": (2.0, 5.0, 25.0, -2.0),
        "Defensa Sólida": (-1.0, 4.0, 12.0, 1.0),
        "Juego Equilibrado": (5.0, 5.0, 5.0, 5.0),
        "Ventaja The Strongest": (0.0, 3.0, 10.0, -5.0),
        "Ataque Sorpresa": (3.0, 8.0, 2.0, 4.0),
        "Defensa Perfecta": (-2.0, -1.0, 20.0, 3.0)
    }
    
    escenario = st.selectbox(
        "Selecciona un escenario",
        list(escenarios.keys()),
        index=list(escenarios.keys()).index(st.session_state.escenario_actual) 
        if st.session_state.escenario_actual in escenarios else 0
    )
    
    st.session_state.escenario_actual = escenario
    default_a11, default_a12, default_a21, default_a22 = escenarios[escenario]
    
    st.markdown("---")
    st.markdown("#### 🎮 Matriz de Pagos")
    st.markdown("*Yardas ganadas por Bolívar*")
    
    col_bandas, col_centro = st.columns(2)
    
    with col_bandas:
        st.markdown("**vs Defensa Bandas**")
        a11 = st.number_input("🏃 Bandas", value=default_a11, step=0.5, format="%.1f", key="a11")
        a21 = st.number_input("🎯 Centro", value=default_a21, step=0.5, format="%.1f", key="a21")
    
    with col_centro:
        st.markdown("**vs Defensa Centro**")
        a12 = st.number_input("🏃 Bandas", value=default_a12, step=0.5, format="%.1f", key="a12")
        a22 = st.number_input("🎯 Centro", value=default_a22, step=0.5, format="%.1f", key="a22")
    
    st.markdown("---")
    
    st.markdown("#### 🎨 Visualización")
    mostrar_formulas = st.checkbox("Mostrar fórmulas matemáticas", value=True)
    mostrar_graficos = st.checkbox("Mostrar gráficos interactivos", value=True)
    
    st.markdown("---")
    
    if st.button("💾 Guardar este escenario", use_container_width=True):
        escenario_data = {
            'nombre': f"Escenario {len(st.session_state.historial) + 1}",
            'fecha': datetime.now().strftime("%Y-%m-%d %H:%M"),
            'matriz': {'a11': a11, 'a12': a12, 'a21': a21, 'a22': a22}
        }
        st.session_state.historial.append(escenario_data)
        st.success("✅ Escenario guardado!")
    
    if st.session_state.historial:
        st.markdown("---")
        st.markdown("#### 📜 Historial")
        for i, esc in enumerate(st.session_state.historial[-5:]):
            st.caption(f"{i+1}. {esc['nombre']} - {esc['fecha']}")

# --- FUNCIONES ---
def calcular_estrategias(a11, a12, a21, a22):
    """Calcula todas las estrategias y resultados del juego"""
    
    maximin = max(min(a11, a12), min(a21, a22))
    minimax = min(max(a11, a21), max(a12, a22))
    solucion_pura = (maximin == minimax)
    
    resultado = {
        'maximin': maximin,
        'minimax': minimax,
        'solucion_pura': solucion_pura,
        'p': None,
        'q': None,
        'valor_juego': None,
        'recomendacion': None
    }
    
    if not solucion_pura:
        try:
            denominador = a12 - a11 - a21 + a22
            if denominador != 0:
                p = (a22 - a21) / denominador
                p = max(0, min(1, p))
                
                q = (a22 - a12) / (a21 - a11 - a12 + a22)
                q = max(0, min(1, q))
                
                valor_juego = p * a11 + (1 - p) * a21
                
                resultado['p'] = p
                resultado['q'] = q
                resultado['valor_juego'] = valor_juego
                
                if valor_juego > 3:
                    resultado['recomendacion'] = "✅ Ventaja significativa para Bolívar"
                elif valor_juego > 0:
                    resultado['recomendacion'] = "⚖️ Ligera ventaja para Bolívar"
                elif valor_juego > -3:
                    resultado['recomendacion'] = "⚠️ Ligera ventaja para The Strongest"
                else:
                    resultado['recomendacion'] = "❌ Ventaja significativa para The Strongest"
        except:
            pass
    
    return resultado

# --- MAIN ---
st.markdown('<h1 class="main-title">⚽ Teoría de Juegos: El Clásico Paceño</h1>', unsafe_allow_html=True)
st.markdown('<p class="sub-title">🏆 Club Bolívar vs The Strongest - Simulador de Estrategias Mixtas 🏆</p>', unsafe_allow_html=True)

# --- EQUIPOS ---
col_team1, col_team2 = st.columns(2)
with col_team1:
    st.markdown('<div class="team-bolivar">⚽ BOLÍVAR - ATAQUE</div>', unsafe_allow_html=True)
with col_team2:
    st.markdown('<div class="team-strongest">🛡️ THE STRONGEST - DEFENSA</div>', unsafe_allow_html=True)

st.markdown("---")

# --- MATRIZ DE PAGOS (SIN STYLER) ---
st.markdown("### 📊 Matriz de Pagos")

col1, col2, col3 = st.columns([1, 2, 1])

with col2:
    # Crear DataFrame simple
    matriz_df = pd.DataFrame(
        [[a11, a12], [a21, a22]],
        index=["🏃 Ataque por Bandas", "🎯 Ataque por el Centro"],
        columns=["🛡️ Defensa en Bandas", "🛡️ Defensa en el Centro"]
    )
    
    # Mostrar sin estilos complejos
    st.dataframe(matriz_df.style.format("{:.1f} yd"), use_container_width=True, height=180)

st.markdown("---")

# --- CÁLCULOS ---
resultado = calcular_estrategias(a11, a12, a21, a22)

# --- RESULTADOS ---
st.markdown('<div class="fade-in">', unsafe_allow_html=True)
st.markdown("### 📈 Resultados del Análisis")

col_metric1, col_metric2, col_metric3, col_metric4 = st.columns(4)

with col_metric1:
    st.metric(
        label="Maximin (Bolívar)",
        value=f"{resultado['maximin']:.1f} yd"
    )

with col_metric2:
    st.metric(
        label="Minimax (The Strongest)",
        value=f"{resultado['minimax']:.1f} yd"
    )

with col_metric3:
    if resultado['solucion_pura']:
        st.metric(label="Estrategia", value="✅ PURA")
    else:
        st.metric(label="Estrategia", value="🔄 MIXTA")

with col_metric4:
    if resultado['valor_juego'] is not None:
        st.metric(
            label="Valor del Juego",
            value=f"{resultado['valor_juego']:.2f} yd"
        )
    else:
        st.metric(label="Valor del Juego", value="N/A")

# --- ESTRATEGIAS ÓPTIMAS ---
st.markdown("### 🎯 Estrategias Óptimas")

if resultado['solucion_pura']:
    st.success(f"""
    ✅ **Estrategia Pura Encontrada**
    
    **Valor del juego:** {resultado['maximin']:.1f} yardas por jugada
    
    **Interpretación:** 
    - Bolívar tiene una estrategia dominante
    - The Strongest no puede reducir este resultado
    - Ambos equipos deben jugar siempre la misma estrategia
    """)
else:
    col_bol, col_ts = st.columns(2)
    
    with col_bol:
        st.markdown("#### ⚽ Bolívar (Ataque)")
        if resultado['p'] is not None:
            p = resultado['p']
            
            st.progress(p, text=f"🏃 Bandas: {p:.1%}")
            st.progress(1-p, text=f"🎯 Centro: {(1-p):.1%}")
    
    with col_ts:
        st.markdown("#### 🛡️ The Strongest (Defensa)")
        if resultado['q'] is not None:
            q = resultado['q']
            
            st.progress(q, text=f"🛡️ Bandas: {q:.1%}")
            st.progress(1-q, text=f"🛡️ Centro: {(1-q):.1%}")
    
    # --- VALOR DEL JUEGO ---
    st.markdown("### ⚡ Resultado Esperado")
    
    if resultado['valor_juego'] is not None:
        valor = resultado['valor_juego']
        
        col_val1, col_val2, col_val3 = st.columns(3)
        
        with col_val1:
            st.markdown(f"""
            <div class="result-card">
                <h4>Yardas por Jugada</h4>
                <h2>{valor:.2f}</h2>
            </div>
            """, unsafe_allow_html=True)
        
        with col_val2:
            if valor > 0:
                st.markdown(f"""
                <div class="result-card-success">
                    <h4>Ventaja Bolívar</h4>
                    <h2>+{valor:.2f}</h2>
                </div>
                """, unsafe_allow_html=True)
            else:
                st.markdown(f"""
                <div class="result-card-warning">
                    <h4>Ventaja The Strongest</h4>
                    <h2>{valor:.2f}</h2>
                </div>
                """, unsafe_allow_html=True)
        
        with col_val3:
            if resultado['p'] is not None:
                factor_sorpresa = min(resultado['p'], 1 - resultado['p'])
                st.markdown(f"""
                <div class="result-card-info">
                    <h4>Factor Sorpresa</h4>
                    <h2>{factor_sorpresa:.0%}</h2>
                </div>
                """, unsafe_allow_html=True)

st.markdown('</div>', unsafe_allow_html=True)

# --- GRÁFICOS CON PLOTLY ---
if mostrar_graficos and not resultado['solucion_pura'] and resultado['p'] is not None:
    st.markdown("### 📊 Visualización de Estrategias")
    
    fig = make_subplots(
        rows=1, cols=2,
        subplot_titles=("Estrategia de Bolívar", "Estrategia de The Strongest"),
        specs=[[{'type': 'domain'}, {'type': 'domain'}]]
    )
    
    fig.add_trace(
        go.Pie(
            labels=['Ataque por Bandas', 'Ataque por el Centro'],
            values=[resultado['p'] * 100, (1 - resultado['p']) * 100],
            marker=dict(colors=['#1a237e', '#0d47a1']),
            hole=0.4,
            textinfo='label+percent',
            textposition='inside'
        ),
        row=1, col=1
    )
    
    fig.add_trace(
        go.Pie(
            labels=['Defensa en Bandas', 'Defensa en el Centro'],
            values=[resultado['q'] * 100, (1 - resultado['q']) * 100],
            marker=dict(colors=['#b71c1c', '#c62828']),
            hole=0.4,
            textinfo='label+percent',
            textposition='inside'
        ),
        row=1, col=2
    )
    
    fig.update_layout(
        height=400,
        showlegend=False,
        annotations=[
            dict(text="⚽ Bolívar", x=0.25, y=0.95, font=dict(size=14), showarrow=False),
            dict(text="🛡️ The Strongest", x=0.75, y=0.95, font=dict(size=14), showarrow=False)
        ]
    )
    
    st.plotly_chart(fig, use_container_width=True)

# --- FÓRMULAS ---
if mostrar_formulas and not resultado['solucion_pura'] and resultado['p'] is not None:
    with st.expander("📐 Fórmulas Matemáticas", expanded=False):
        st.markdown("**Probabilidad Bolívar (Bandas):**")
        st.latex(f"p = ({a22:.1f} - {a21:.1f}) / ({a12:.1f} - {a11:.1f} - {a21:.1f} + {a22:.1f}) = {resultado['p']:.3f}")
        
        st.markdown("**Probabilidad The Strongest (Bandas):**")
        st.latex(f"q = ({a22:.1f} - {a12:.1f}) / ({a21:.1f} - {a11:.1f} - {a12:.1f} + {a22:.1f}) = {resultado['q']:.3f}")
        
        st.markdown("**Valor del Juego:**")
        st.latex(f"V = {resultado['p']:.3f}·{a11:.1f} + {1-resultado['p']:.3f}·{a21:.1f} = {resultado['valor_juego']:.3f}")

# --- INTERPRETACIÓN ---
st.markdown("### 💡 Interpretación")

if resultado['solucion_pura']:
    st.info(f"Ambos equipos tienen estrategia fija. Bolívar garantiza {resultado['maximin']:.1f} yardas.")
else:
    col_int1, col_int2 = st.columns(2)
    
    with col_int1:
        st.markdown(f"""
        **🎯 Para Bolívar:**
        - Bandas: **{resultado['p']:.0%}**
        - Centro: **{1-resultado['p']:.0%}**
        - Resultado: {resultado['valor_juego']:.2f} yardas
        """)
    
    with col_int2:
        st.markdown(f"""
        **🎯 Para The Strongest:**
        - Bandas: **{resultado['q']:.0%}**
        - Centro: **{1-resultado['q']:.0%}**
        - Estrategia: Respuesta óptima
        """)
    
    if resultado['valor_juego'] > 3:
        st.success(f"✅ Bolívar tiene ventaja significativa de {resultado['valor_juego']:.2f} yardas")
    elif resultado['valor_juego'] > 0:
        st.info(f"⚖️ Ligera ventaja para Bolívar de {resultado['valor_juego']:.2f} yardas")
    else:
        st.warning(f"⚠️ The Strongest tiene ventaja de {abs(resultado['valor_juego']):.2f} yardas")

# --- HISTORIAL ---
if st.session_state.historial:
    st.markdown("---")
    st.markdown("### 📜 Historial de Escenarios")
    
    historial_df = pd.DataFrame([
        {
            'Escenario': esc['nombre'],
            'Fecha': esc['fecha'],
            'a11': esc['matriz']['a11'],
            'a12': esc['matriz']['a12'],
            'a21': esc['matriz']['a21'],
            'a22': esc['matriz']['a22']
        }
        for esc in st.session_state.historial[-5:]
    ])
    
    st.dataframe(historial_df, use_container_width=True)

# --- FOOTER ---
st.markdown("---")
st.caption("""
**Desarrollado para Investigación Operativa II - UMSA** | 
**Bolivia - 2026** | 
Basado en Teoría de Juegos de Von Neumann y Nash
""")

# --- DESCARGA ---
if not resultado['solucion_pura'] and resultado['p'] is not None:
    st.download_button(
        label="📥 Descargar Resultados (CSV)",
        data=f"Maximin,{resultado['maximin']}\nMinimax,{resultado['minimax']}\np,{resultado['p']}\nq,{resultado['q']}\nValor_Juego,{resultado['valor_juego']}",
        file_name=f"resultados_{datetime.now().strftime('%Y%m%d_%H%M%S')}.csv",
        mime="text/csv"
    )