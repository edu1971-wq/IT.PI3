
import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import numpy as np

# --- Configuração da Página e Definição de Cores ---
st.set_page_config(layout="wide", page_title="Análise Fiscal e Operacional V14 (LOGO À ESQUERDA)",
                     initial_sidebar_state="expanded") 

# Definição das cores do tema (TEMA: VERMELHO, BRANCO E CORES QUENTES/NEUTRAS)
PRIMARY_COLOR = "#A00000"    # Vermelho Escuro (Dark Red) - Para acentuação
SECONDARY_COLOR = "#FF3333"  # Vermelho Vivo Solicitado - Para o fundo principal
DARK_BACKGROUND_COLOR = PRIMARY_COLOR 
TEXT_COLOR = "#FFFFFF"       # Branco (White)
# Cores de destaque para gráficos (sempre quentes ou neutras)
ACCENT_COLORS = ['#FF5733', '#FFC0CB', '#FF8C00', '#FFD700', '#B87333', '#696969'] 
POSITIVE_DELTA_COLOR = "#B87333" # Bronze/Cobre para Positivo/Neutro (Substitui o Verde)
NEGATIVE_DELTA_COLOR = SECONDARY_COLOR # Vermelho Vivo para Negativo/Ruim

# URL do Logo
LOGO_URL = "https://share.google/yAtOmYvzNX1bGGiD5" 

# --- APLICAÇÃO DO CSS (Mantido) ---
st.markdown(
    f"""
    <style>
    /* Fundo principal e Sidebar (Mantidos) */
    .stApp {{ background-color: {SECONDARY_COLOR}; }}
    .stSidebar {{ background-color: {PRIMARY_COLOR} !important; }}
    .stSidebar * {{ color: {TEXT_COLOR} !important; }}
    
    /* Input/Selectbox (Mantidos) */
    div[data-baseweb="select"] ul li, div[data-baseweb="select"] ul li * {{ color: black !important; }}
    .stApp [data-testid="stSelectbox"] div[data-baseweb="select"] > div:first-child,
    .stApp [data-testid="stTextInput"] div[data-baseweb="input"] input,
    .stApp [data-testid="stSelectbox"] div[role="button"] > div:first-child {{
        color: {TEXT_COLOR} !important; 
        background-color: {PRIMARY_COLOR} !important; 
    }}

    /* Contêiner de conteúdo principal (Mantidos) */
    .main .block-container {{
        padding: 2rem;
        background-color: {DARK_BACKGROUND_COLOR}; 
        border-radius: 16px; 
        box-shadow: 0 0 30px 0 rgba(0, 0, 0, 0.7); 
        margin-top: 1rem;
    }}
    
    /* Regras de cor para TODO texto ser BRANCO (Mantidos) */
    .stApp * {{ color: {TEXT_COLOR} !important; }}
    .main .block-container * {{ color: {TEXT_COLOR} !important; }}

    /* Valor das métricas (KPIs) com destaque Bronze/Cobre */
    [data-testid="stMetricValue"] {{
        color: {POSITIVE_DELTA_COLOR} !important; 
        font-size: 2.5rem;
        font-weight: 700;
        text-shadow: 1px 1px 3px rgba(0, 0, 0, 0.9);
    }}
    
    /* --- AJUSTE CRÍTICO: SUBSTITUIÇÃO DO VERDE PELO BRONZE/COBRE --- */
    /* Cor para o delta 'normal' (positivo/bom) - Bronze/Cobre */
    .stApp [data-testid="stMetricDelta"] svg + div {{ color: {POSITIVE_DELTA_COLOR} !important; }}
    .stApp [data-testid="stMetricDelta"] svg[fill="#09ab52"] {{ fill: {POSITIVE_DELTA_COLOR} !important; }}
    /* Cor para o delta 'inverse' (negativo/ruim) - Vermelho Vivo */
    .stApp [data-testid="stMetricDelta"] svg[fill="#ef553b"] + div {{ color: {NEGATIVE_DELTA_COLOR} !important; }}
    .stApp [data-testid="stMetricDelta"] svg[fill="#ef553b"] {{ fill: {NEGATIVE_DELTA_COLOR} !important; }}

    </style>
    """,
    unsafe_allow_html=True
)

# --- INCLUSÃO DO LOGO E TÍTULO (NOVO LAYOUT DE COLUNAS) ---
col_logo, col_title_text = st.columns([0.8, 5]) # Ajustei a proporção para o logo ser menor e o título maior

with col_logo:
    st.image(LOGO_URL, width=125) # Largura ajustada para caber bem na coluna

with col_title_text:
    st.title("📊 Painel de Análise Fiscal e Operacional - Largo de Osasco")
    st.write("Dados extraídos de um relatório fiscal. Use os filtros para analisar o desempenho individual ou geral.")


# --- DADOS E PRÉ-PROCESSAMENTO (Mantido) ---
data = {
    'Linha': [329, 329, 329, 329, 329, 330, 329, 330, 329, 329, 329, 329, 329],
    'Carro': [329, 330, 329, 329, 330, 329, 330, 329, 329, 329, 329, 329, 330],
    'Catraca': ['4:05', '5:15', '6:25', '7:50', '8:55', '10:25', '12:00', '13:30', '14:40', '15:50', '17:05', '18:20', '19:35'],
    'Retorno': ['7:50', '8:55', '10:25', '12:00', '13:30', '14:40', '15:50', '17:05', '18:20', '19:35', '20:50', '22:25', '23:40'],
    'Motorista': ['Odenilton', 'Odenilton', 'Jessy', 'Jessy', 'Odenilton', 'Odenilton', 'Odenilton', 'Odenilton', 'L Daniel', 'Dantas', 'S Daniel', 'Dantas', 'S Daniel'],
    'Pass.': [24, 22, 44, 16, 17, 13, 15, 8, 15, 17, 17, 17, 19],
    'Observações': [None, None, None, None, None, None, None, None, 'REND', None, None, None, None],
    'Tempo': [44, 46, 67, 45, 54, 48, 51, 45, 47, 47, 52, 46, 52] 
}
df = pd.DataFrame(data)
df['REND'] = df['Observações'].astype(str).str.contains('REND', na=False)

def calculate_duration(row):
    try:
        catraca = pd.to_datetime(row['Catraca'], format='%H:%M')
        retorno = pd.to_datetime(row['Retorno'], format='%H:%M')
        duration = (retorno - catraca).total_seconds() / 60
        if duration < 0: duration += 24 * 60
        return duration
    except ValueError: return np.nan 

df['Duração (minutos)'] = df.apply(calculate_duration, axis=1)
df.dropna(subset=['Duração (minutos)'], inplace=True) 
df['Aproveitamento (Pass/min)'] = df['Pass.'] / df['Duração (minutos)']

if df.empty: st.error("ERRO: O DataFrame principal ficou vazio.") ; st.stop()

# --- FUNÇÕES PLOTLY (Mantido) ---
def create_gauge(value, reference, title, unit, color_val, color_ref):
    max_val = max(value * 1.3, reference * 1.3, 30) 
    fig = go.Figure(go.Indicator(
        mode = "number+gauge",
        value = value,
        domain = {'x': [0, 1], 'y': [0, 1]},
        title = {'text': title, 'font': {'size': 14, 'color': TEXT_COLOR}}, 
        number={'suffix': unit, 'font': {'size': 32, 'color': POSITIVE_DELTA_COLOR}}, 
        gauge = {
            'shape': "angular",
            'axis': {'range': [None, max_val], 'tickwidth': 1, 'tickcolor': "darkgray", 'tickfont': {'color': TEXT_COLOR}},
            'bar': {'color': color_val},
            'steps' : [
                {'range': [0, reference * 0.9], 'color': 'rgba(255, 230, 230, 0.2)'}, 
                {'range': [reference * 0.9, reference * 1.1], 'color': ACCENT_COLORS[1]}, 
                {'range': [reference * 1.1, max_val], 'color': 'rgba(255, 230, 230, 0.2)'}, 
            ],
            'threshold': {
                'line': {'color': color_ref, 'width': 4}, 
                'thickness': 0.75, 
                'value': reference
            }
        }))
    
    fig.update_layout(height=170, margin=dict(t=50, b=0, l=0, r=0), 
                      plot_bgcolor='rgba(0,0,0,0)', paper_bgcolor='rgba(0,0,0,0)')
    return fig

def update_plotly_layout(fig, showlegend=True):
    fig.update_layout(plot_bgcolor='rgba(0,0,0,0)', paper_bgcolor='rgba(0,0,0,0)',
                      font=dict(color=TEXT_COLOR),
                      title_font_size=16,
                      xaxis=dict(showgrid=True, gridcolor='rgba(255,255,255,0.1)'), 
                      yaxis=dict(showgrid=True, gridcolor='rgba(255,255,255,0.1)'),
                      legend_font_color=TEXT_COLOR,
                      showlegend=showlegend)
    return fig

# --- FILTRO DE KPI (TOPO) ---
all_drivers = ['Total Geral'] + sorted(df['Motorista'].dropna().unique())
col_select, _ = st.columns([1, 3])
with col_select:
    selected_driver = st.selectbox("Selecione o Motorista para Análise de KPIs (Acima):", all_drivers)

filtered_df = df if selected_driver == 'Total Geral' else df[df['Motorista'] == selected_driver]

# --- KPIs e Métricas de Desempenho (Mantido) ---
st.subheader(f"🔑 Performance Comparada - **{'Total Geral' if selected_driver == 'Total Geral' else selected_driver}**")

# Cálculo das Métricas
if not filtered_df.empty:
    avg_pass_per_trip = filtered_df['Pass.'].mean()
    total_pass = filtered_df['Pass.'].sum()
    avg_duration_min = filtered_df['Duração (minutos)'].mean()
    total_trips = len(filtered_df)
    avg_aproveitamento = filtered_df['Aproveitamento (Pass/min)'].mean()
else:
    avg_pass_per_trip, total_pass, avg_duration_min, total_trips, avg_aproveitamento = 0, 0, 0, 0, 0

baseline_avg_pass = df['Pass.'].mean()
baseline_avg_duration = df['Duração (minutos)'].mean()
baseline_avg_aproveitamento = df['Aproveitamento (Pass/min)'].mean()

kpi_col1, kpi_col2, kpi_col3, kpi_col4 = st.columns(4)

# KPI 1: Total Viagens
with kpi_col1:
    st.metric(label="Total de Viagens", value=total_trips, delta_color="off")
    st.markdown('<div style="height: 170px;"></div>', unsafe_allow_html=True) 

# KPI 2: Total Passageiros
with kpi_col2:
    st.metric(label="Total de Passageiros", value=int(total_pass), delta_color="off")
    st.markdown('<div style="height: 170px;"></div>', unsafe_allow_html=True) 

# KPI 3: Média de Passageiros/Viagem (Medidor)
with kpi_col3:
    delta_pass = avg_pass_per_trip - baseline_avg_pass
    st.metric(
        label="Média de Passageiros/Viagem",
        value=f"{avg_pass_per_trip:.2f}",
        delta=f"{delta_pass:.2f} (vs Média Geral)",
        delta_color="normal" if delta_pass > 0 else "inverse" 
    )
    fig_kpi3 = create_gauge(
        value=avg_pass_per_trip, 
        reference=baseline_avg_pass, 
        title="Meta: Média Geral", 
        unit="pass.", 
        color_val=ACCENT_COLORS[0],
        color_ref=TEXT_COLOR 
    )
    st.plotly_chart(fig_kpi3, use_container_width=True)

# KPI 4: Média de Duração (min) (Medidor)
with kpi_col4:
    delta_duration = avg_duration_min - baseline_avg_duration
    st.metric(
        label="Média de Duração (min)",
        value=f"{avg_duration_min:.1f}",
        delta=f"{delta_duration:.1f} (vs Média Geral)",
        delta_color="inverse" if delta_duration > 0 else "normal" 
    )
    fig_kpi4 = create_gauge(
        value=avg_duration_min, 
        reference=baseline_avg_duration, 
        title="Meta: Média Geral", 
        unit="min", 
        color_val=PRIMARY_COLOR,
        color_ref=TEXT_COLOR 
    )
    st.plotly_chart(fig_kpi4, use_container_width=True)


st.markdown("---")

# --- NOVO BLOCO: GRÁFICOS DE PIZZA (Distribuição Categórica) ---
st.subheader("🥧 Distribuição de Viagens por Linha e Carro")

col_pie_linha, col_pie_carro = st.columns(2)

# Gráfico de Pizza por Linha
with col_pie_linha:
    st.markdown("##### 🗺️ Distribuição de Viagens por Linha")
    df_linha_count = df['Linha'].value_counts().reset_index()
    df_linha_count.columns = ['Linha', 'Contagem']
    
    fig_pie_linha = px.pie(
        df_linha_count, 
        names='Linha', 
        values='Contagem', 
        title='Viagens por Número da Linha',
        color_discrete_sequence=ACCENT_COLORS 
    )
    fig_pie_linha.update_traces(textposition='inside', textinfo='percent+label')
    st.plotly_chart(update_plotly_layout(fig_pie_linha), use_container_width=True)

# Gráfico de Pizza por Carro
with col_pie_carro:
    st.markdown("##### 🚗 Distribuição de Viagens por Carro")
    df_carro_count = df['Carro'].value_counts().reset_index()
    df_carro_count.columns = ['Carro', 'Contagem']
    
    fig_pie_carro = px.pie(
        df_carro_count, 
        names='Carro', 
        values='Contagem', 
        title='Viagens por Número do Carro',
        color_discrete_sequence=ACCENT_COLORS[2:] + ACCENT_COLORS[:2] # Uso de cores quentes/neutras
    )
    fig_pie_carro.update_traces(textposition='inside', textinfo='percent+label')
    st.plotly_chart(update_plotly_layout(fig_pie_carro), use_container_width=True)

st.markdown("---")

# --- BLOCO PRINCIPAL: FILTROS E NOVOS GRÁFICOS DINÂMICOS (Mantido) ---
st.subheader("🚀 Análise Dinâmica: Eficiência vs. Duração")

with st.expander("🛠️ Filtros de Comparação Detalhada e Tabela Resumo", expanded=False):
    col_filters_select, col_filters_info = st.columns([1, 1])

    with col_filters_select:
        selected_drivers_charts = st.multiselect(
            "Motoristas em Análise:",
            sorted(df['Motorista'].dropna().unique()),
            default=sorted(df['Motorista'].dropna().unique())
        )
        include_rend = st.checkbox(
            "Incluir Viagens 'REND' (Rendimento)?",
            value=True
        )

    with col_filters_info:
        filtered_df_charts = df[df['Motorista'].isin(selected_drivers_charts)]
        if not include_rend:
            filtered_df_charts = filtered_df_charts[~filtered_df_charts['REND']]
            
        st.metric(label="Total de Viagens na Seleção", value=len(filtered_df_charts))
        st.metric(label="Média de Aproveitamento (Pass/min)", value=f"{filtered_df_charts['Aproveitamento (Pass/min)'].mean():.3f}")


col_chart_scatter, col_chart_box = st.columns([2.5, 1.5])

# --- Gráfico 1: Gráfico de Dispersão Bubble (Eficiência) ---
with col_chart_scatter:
    st.markdown("##### 🔍 Eficiência Operacional (Passageiros vs. Duração)")
    
    if not filtered_df_charts.empty:
        fig_scatter = px.scatter(
            filtered_df_charts, 
            x='Duração (minutos)', 
            y='Pass.',
            size='Aproveitamento (Pass/min)', 
            color='Motorista',
            hover_name='Motorista',
            color_discrete_sequence=ACCENT_COLORS, 
            title='Viagens: Duração vs. Passageiros (Tamanho = Eficiência)',
            size_max=40 
        )
        
        fig_scatter.add_hline(y=baseline_avg_pass, line_dash="dash", line_color=POSITIVE_DELTA_COLOR, annotation_text="Média Pass.", annotation_position="top right")
        fig_scatter.add_vline(x=baseline_avg_duration, line_dash="dash", line_color=PRIMARY_COLOR, annotation_text="Média Duração", annotation_position="bottom right")

        fig_scatter.update_layout(
            xaxis_title='Duração da Viagem (min) ⬅️ (Ruim)',
            yaxis_title='Passageiros ⬆️ (Bom)'
        )
        st.plotly_chart(update_plotly_layout(fig_scatter, showlegend=True), use_container_width=True)
    else:
        st.info("Nenhum dado selecionado para o Gráfico de Dispersão.")

# --- Gráfico 2: Distribuição Completa do Tempo de Viagem (Box Plot) ---
with col_chart_box:
    st.markdown("##### 📦 Distribuição do Tempo de Viagem (min) por Motorista")
    
    if not filtered_df_charts.empty:
        fig_box = px.box(filtered_df_charts, 
                         y='Duração (minutos)', 
                         x='Motorista', 
                         color='Motorista',
                         color_discrete_sequence=ACCENT_COLORS, 
                         title="Mediana, Quartis e Outliers",
                         height=500)
        
        fig_box.add_hline(y=baseline_avg_duration, line_dash="dot", line_color=TEXT_COLOR, annotation_text="Média Geral", annotation_position="top right")
        
        fig_box.update_layout(
            xaxis_title='',
            yaxis_title='Duração da Viagem (min)',
            showlegend=False
        )
        st.plotly_chart(update_plotly_layout(fig_box), use_container_width=True)
            
    else:
        st.info("Nenhuma duração selecionada para o Box Plot.")


# --- Tabela de Dados Originais Colorida (Mantido) ---
st.markdown("---") 
st.header("📋 Tabela de Dados Detalhados e Eficiência por Viagem")

numeric_cols = ['Tempo', 'Duração (minutos)', 'Pass.', 'Aproveitamento (Pass/min)'] 
display_cols = ['Linha', 'Carro', 'Catraca', 'Retorno', 'Duração (minutos)', 'Pass.', 'Motorista', 'Aproveitamento (Pass/min)', 'Observações']

if not filtered_df.empty:
    cols_to_style = [col for col in numeric_cols if col in filtered_df.columns]
    valid_display_cols = [col for col in display_cols if col in filtered_df.columns]
    
    # Garantindo que o background_gradient usa colormap sem verde (OrRd, Reds_r são boas opções)
    styled_df = filtered_df[valid_display_cols].style.background_gradient(
        subset=['Aproveitamento (Pass/min)'], 
        cmap='OrRd', 
    ).background_gradient(
        subset=['Duração (minutos)'], 
        cmap='Reds_r' 
    ).format({'Aproveitamento (Pass/min)': "{:.3f}", 'Duração (minutos)': "{:.1f}"})
    
    styled_df.set_properties(**{'color': TEXT_COLOR})
    
    st.dataframe(styled_df, use_container_width=True, height=400)
else:
    st.info("O filtro não retornou dados para exibição na tabela.")

# --- Aba de Dashboards Adicionais (Mantidas) ---
st.markdown("---")
st.header("➕ Outras Análises - Relatórios Diversos")

tab_frota, tab_cumprimento, tab_passageiros_fluxo = st.tabs(["Resumo da Frota", "Fator de Cumprimento", "Fluxo de Passageiros (Linha 378TRO)"])

with tab_frota:
    st.subheader('Resumo da Frota - Domingos e Feriados')
    data_domingos = {
        'Unidade': ['Intermunicipal G1', 'Municipal Osasco G4', 'Seletivo G4', 'Total Osasco G1+G4', 'Intermunicipal G5', 'Total Santana G5'],
        'Frota Média': [42.0, 45.0, 2.0, 89.0, 23.5, 44.5],
        'Total Viagens': [598, 715, 20, 1333, 259, 528]
    }
    df_domingos = pd.DataFrame(data_domingos)
    
    st.markdown("##### Frota Média ")
    fig_frota_media = px.bar(df_domingos, x='Unidade', y='Frota Média',
                             title='Frota Média por Unidade (Domingos e Feriados)',
                             color='Frota Média',
                             color_continuous_scale=px.colors.sequential.OrRd) 
    st.plotly_chart(update_plotly_layout(fig_frota_media, showlegend=False), use_container_width=True)
    
    st.markdown("##### Total de Viagens ")
    fig_total_viagens_frota = px.bar(df_domingos, x='Unidade', y='Total Viagens',
                                     color='Total Viagens',
                                     color_continuous_scale=px.colors.sequential.Reds) 
    st.plotly_chart(update_plotly_layout(fig_total_viagens_frota, showlegend=False), use_container_width=True)

with tab_cumprimento:
    st.subheader('Fator de Cumprimento de Viagens - Janeiro a Agosto/2025')
    data_cumprimento = {
        'Dia': [1, 2, 3, 4, 5],
        'NÚCLEO 1': [99.66, 100.00, 99.50, 99.56, 99.89],
        'NÚCLEO 4': [99.41, 99.59, 99.60, 99.78, 99.83],
        'NÚCLEO 5': [94.48, 98.30, 99.12, 99.59, 99.73],
        'SOMA DOS NÚCLEOS': [98.24, 99.35, 99.42, 99.65, 99.82]
    }
    df_cumprimento = pd.DataFrame(data_cumprimento).set_index('Dia')
    
    # Mantendo cores quentes/neutras (Vermelho Vivo, Vermelho Escuro, Laranja, Cinza)
    fig_cumprimento = px.line(df_cumprimento, x=df_cumprimento.index, y=['NÚCLEO 1', 'NÚCLEO 4', 'NÚCLEO 5', 'SOMA DOS NÚCLEOS'],
                              title='Fator de Cumprimento de Viagens por Dia',
                              color_discrete_sequence=[SECONDARY_COLOR, PRIMARY_COLOR, ACCENT_COLORS[2], ACCENT_COLORS[4]]) 
    fig_cumprimento.update_traces(mode='lines+markers', marker={'size': 10})
    st.plotly_chart(update_plotly_layout(fig_cumprimento), use_container_width=True)
    
    st.markdown("##### Tabela de Dados")
    st.dataframe(df_cumprimento.style.background_gradient(cmap='Reds_r').set_properties(**{'color': TEXT_COLOR}), use_container_width=True)

with tab_passageiros_fluxo:
    st.subheader('Fluxo de Passageiros por Hora - Linha 378TRO ')
    data_passageiros = {
        'Hora': ['04:40', '05:00', '05:30', '05:45', '06:00'],
        'Passageiros': [34, 30, 31, 45, 26]
    }
    df_passageiros_fluxo = pd.DataFrame(data_passageiros)
    
    fig_bar = go.Bar(x=df_passageiros_fluxo['Hora'], y=df_passageiros_fluxo['Passageiros'],
                     name='Passageiros', marker_color=ACCENT_COLORS[2]) # Laranja
    
    window_size = 2
    df_passageiros_fluxo['Média Móvel'] = df_passageiros_fluxo['Passageiros'].rolling(window=window_size, min_periods=1).mean()
    fig_line = go.Scatter(x=df_passageiros_fluxo['Hora'], y=df_passageiros_fluxo['Média Móvel'],
                          mode='lines+markers',
                          name='Média Móvel',
                          line=dict(color=ACCENT_COLORS[0], width=4), # Vermelho/Quente
                          marker=dict(size=10, color=ACCENT_COLORS[0]))
    
    fig_final = go.Figure(data=[fig_bar, fig_line])
    fig_final.update_layout(title_text='Fluxo de Passageiros por Hora na Linha 378TRO',
                            yaxis_title='Número de Passageiros',
                            xaxis_title='Hora')
    
    fig_final = update_plotly_layout(fig_final)
    
    st.plotly_chart(fig_final, use_container_width=True)
    st.info(f"A Média Móvel (Laranja-Vermelho) utiliza uma janela de {window_size} horas para suavizar o fluxo e mostrar a tendência.")