import streamlit as st
import pandas as pd

st.set_page_config(page_title="Painel de Capa Pro FF", page_icon="🎯")

st.title("🎯 Painel de Otimização de Sensibilidade (Capa)")
st.markdown("---")

# Barra Lateral - Configurações Atuais
st.sidebar.header("Configurações do Dispositivo")
dpi_atual = st.sidebar.number_input("DPI Atual do Celular/Emulador", min_value=100, max_value=2000, value=440)
sensi_geral = st.sidebar.slider("Sensibilidade Geral no Jogo", 0, 100, 90)
sensi_reddot = st.sidebar.slider("Sensibilidade Red Dot", 0, 100, 85)

# Lógica de Cálculo de Índice de Resposta
# O índice de capa (Ic) é uma relação entre DPI e Sensi
indice_capa = (dpi_atual * (sensi_geral / 100)) / 10

st.subheader("🚀 Análise de Performance para Capa")

col1, col2 = st.columns(2)

with col1:
    st.metric(label="Índice de Facilidade de Capa", value=f"{indice_capa:.2f}")
    if indice_capa < 40:
        st.warning("Sensibilidade Baixa: Você precisará de muito esforço físico para subir o capa.")
    elif 40 <= indice_capa <= 70:
        st.success("Sensibilidade Equilibrada: Ideal para armas de SMG e AR.")
    else:
        st.error("Sensibilidade Alta: Cuidado, a mira pode 'passar' da cabeça com facilidade.")

with col2:
    # Cálculo de Taxa de HS Necessária
    abates = st.number_input("Total de Abates na Partida", min_value=1, value=10)
    hs = st.number_input("Abates por Capa (HS)", min_value=0, max_value=abates, value=5)
    taxa_hs = (hs / abates) * 100
    st.metric(label="Sua Taxa de HS %", value=f"{taxa_hs:.1f}%")

# Sugestão de Ajuste Fino
st.markdown("### 🛠️ Sugestão de Ajuste para 'Grudar' na Cabeça")
if taxa_hs < 50:
    st.info(f"Para melhorar seu capa, tente aumentar sua DPI para **{int(dpi_atual * 1.1)}** ou a Geral para **{min(sensi_geral + 5, 100)}**.")
else:
    st.success("Sua configuração está excelente! Mantenha o treino de 'puxada' constante.")

# Tabela de Referência
st.markdown("---")
st.subheader("📋 Tabela de Referência (Pro Players)")
data = {
    "Estilo de Jogo": ["Rushador (SMG)", "Suporte (AR)", "Sniper"],
    "DPI Recomendada": ["600-800", "400-600", "400-500"],
    "Sensi Geral": ["95-100", "80-90", "50-70"]
}
st.table(pd.DataFrame(data))
