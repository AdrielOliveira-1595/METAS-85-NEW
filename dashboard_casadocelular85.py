import streamlit as st
import pandas as pd
from datetime import datetime, date

# ─────────────────────────────────────────────
# CONFIGURAÇÃO DA PÁGINA
# ─────────────────────────────────────────────
st.set_page_config(
    page_title="Casa do Celular · Dashboard",
    page_icon="📱",
    layout="wide",
    initial_sidebar_state="collapsed",
)

# ─────────────────────────────────────────────
# CSS PERSONALIZADO — Visual mobile-first
# ─────────────────────────────────────────────
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Rajdhani:wght@600;700&family=Inter:wght@400;500;600&display=swap');

/* Base */
html, body, [class*="css"] {
    font-family: 'Inter', sans-serif;
}

/* Fundo escuro premium */
.stApp {
    background: linear-gradient(135deg, #0a0a14 0%, #10101f 60%, #0d0d1a 100%);
    color: #e8e8f0;
}

/* Sidebar */
section[data-testid="stSidebar"] {
    background: #0f0f1e;
    border-right: 1px solid #1e1e3a;
}

/* Header do app */
.main-header {
    text-align: center;
    padding: 1.2rem 0 0.5rem 0;
    margin-bottom: 0.5rem;
}
.main-header h1 {
    font-family: 'Rajdhani', sans-serif;
    font-size: 2rem;
    font-weight: 700;
    background: linear-gradient(90deg, #f5a623, #ff6b35);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    margin: 0;
    letter-spacing: 1px;
}
.main-header p {
    color: #6b6b9a;
    font-size: 0.8rem;
    margin: 0.2rem 0 0 0;
    letter-spacing: 2px;
    text-transform: uppercase;
}

/* Cards de métricas */
.metric-card {
    background: linear-gradient(135deg, #13132a 0%, #1a1a35 100%);
    border: 1px solid #2a2a50;
    border-radius: 12px;
    padding: 1rem;
    text-align: center;
    margin-bottom: 0.5rem;
    box-shadow: 0 4px 20px rgba(0,0,0,0.4);
}
.metric-card .label {
    font-size: 0.7rem;
    color: #7070a0;
    text-transform: uppercase;
    letter-spacing: 1.5px;
    margin-bottom: 0.3rem;
}
.metric-card .value {
    font-family: 'Rajdhani', sans-serif;
    font-size: 1.6rem;
    font-weight: 700;
    color: #f5a623;
    line-height: 1.1;
}
.metric-card .value.danger { color: #ff4d6d; }
.metric-card .value.success { color: #4ade80; }
.metric-card .sub {
    font-size: 0.72rem;
    color: #5a5a8a;
    margin-top: 0.2rem;
}

/* Barra de progresso gamificada */
.progress-wrapper {
    background: #13132a;
    border: 1px solid #2a2a50;
    border-radius: 12px;
    padding: 0.9rem 1rem;
    margin-bottom: 0.5rem;
}
.progress-store-name {
    font-family: 'Rajdhani', sans-serif;
    font-size: 1rem;
    font-weight: 700;
    color: #c8c8f0;
    margin-bottom: 0.15rem;
}
.progress-info {
    display: flex;
    justify-content: space-between;
    font-size: 0.72rem;
    color: #6060a0;
    margin-bottom: 0.4rem;
}
.progress-bar-bg {
    background: #1e1e3a;
    border-radius: 999px;
    height: 10px;
    overflow: hidden;
}
.progress-bar-fill {
    height: 100%;
    border-radius: 999px;
    transition: width 0.6s ease;
}

/* Podium / ranking vendedores */
.ranking-row {
    display: flex;
    align-items: center;
    gap: 0.7rem;
    background: #13132a;
    border: 1px solid #2a2a50;
    border-radius: 10px;
    padding: 0.65rem 0.9rem;
    margin-bottom: 0.4rem;
}
.rank-pos {
    font-family: 'Rajdhani', sans-serif;
    font-size: 1.1rem;
    font-weight: 700;
    width: 28px;
    text-align: center;
    color: #4a4a7a;
}
.rank-pos.gold   { color: #f5a623; }
.rank-pos.silver { color: #b0b0c8; }
.rank-pos.bronze { color: #cd7f32; }
.rank-name {
    flex: 1;
    font-size: 0.85rem;
    color: #d0d0ee;
    font-weight: 500;
}
.rank-store {
    font-size: 0.7rem;
    color: #5a5a8a;
}
.rank-value {
    font-family: 'Rajdhani', sans-serif;
    font-size: 1rem;
    font-weight: 700;
    color: #f5a623;
}

/* Título de seção */
.section-title {
    font-family: 'Rajdhani', sans-serif;
    font-size: 1.1rem;
    font-weight: 700;
    color: #a0a0d0;
    text-transform: uppercase;
    letter-spacing: 2px;
    margin: 1.2rem 0 0.6rem 0;
    border-left: 3px solid #f5a623;
    padding-left: 0.6rem;
}

/* Badge de rede */
.network-badge {
    display: inline-block;
    background: linear-gradient(90deg, #f5a623, #ff6b35);
    color: #0a0a14;
    font-family: 'Rajdhani', sans-serif;
    font-weight: 700;
    font-size: 0.75rem;
    padding: 0.15rem 0.6rem;
    border-radius: 999px;
    letter-spacing: 1px;
    margin-right: 0.4rem;
    vertical-align: middle;
}

/* Upload area */
.upload-hint {
    text-align: center;
    padding: 2rem;
    color: #4a4a7a;
    font-size: 0.9rem;
}

/* Tabs */
.stTabs [data-baseweb="tab-list"] {
    gap: 8px;
    background: transparent;
}
.stTabs [data-baseweb="tab"] {
    background: #13132a;
    border: 1px solid #2a2a50;
    border-radius: 8px;
    color: #7070a0;
    font-family: 'Rajdhani', sans-serif;
    font-size: 0.95rem;
    font-weight: 600;
    padding: 0.4rem 1rem;
}
.stTabs [aria-selected="true"] {
    background: linear-gradient(90deg, #f5a623, #ff6b35) !important;
    color: #0a0a14 !important;
    border: none !important;
}

/* Ocultar elementos padrão do Streamlit */
#MainMenu, footer, header { visibility: hidden; }
</style>
""", unsafe_allow_html=True)

# ─────────────────────────────────────────────
# CONSTANTES DE NEGÓCIO
# ─────────────────────────────────────────────
METAS_MAIO = {
    "Cariacica":          450_000.00,
    "Itabuna":            390_000.00,
    "Praia da Costa":     130_000.00,
    "Moxuara":            270_000.00,
    "Laranjeiras":        220_000.00,
    "Barreiras":          280_000.00,
    "Teixeira de Freitas":225_000.00,
    "Montserrat":         165_000.00,
    "Serra":              210_000.00,
    "Linhares":           210_000.00,
    "São Mateus":         450_000.00,
}

REDES = {
    "Titas 1 — Talysson": ["Cariacica", "Itabuna", "Praia da Costa", "Moxuara"],
    "Titas 2 — Adriel":   ["Laranjeiras", "Barreiras", "Teixeira de Freitas"],
    "Titas 3 — Arthur":   ["Montserrat", "Serra", "Linhares", "São Mateus"],
}

METAS_REDE_85 = {
    "Titas 1 — Talysson": 1_054_000.00,
    "Titas 2 — Adriel":   616_250.00,
    "Titas 3 — Arthur":   879_750.00,
}

META_REDE_100 = {
    "Titas 1 — Talysson": 1_240_000.00,
    "Titas 2 — Adriel":   725_000.00,
    "Titas 3 — Arthur":   1_035_000.00,
}

STATUS_NEGATIVO = ["cancelamento", "devolução", "devolucao", "cancelado", "devolvido"]

PRAZO_META = date(2026, 5, 24)

# ─────────────────────────────────────────────
# HELPERS
# ─────────────────────────────────────────────
def formatar_brl(v):
    return f"R$ {v:,.2f}".replace(",", "X").replace(".", ",").replace("X", ".")

def bar_color(pct):
    if pct >= 85: return "#4ade80"
    if pct >= 60: return "#f5a623"
    return "#ff4d6d"

def rank_medal(i):
    if i == 1: return "🥇", "gold"
    if i == 2: return "🥈", "silver"
    if i == 3: return "🥉", "bronze"
    return f"#{i}", ""

def progress_html(nome, vendido, meta_85, meta_100, badge=None):
    pct_85  = min(vendido / meta_85  * 100, 100) if meta_85  else 0
    pct_100 = min(vendido / meta_100 * 100, 100) if meta_100 else 0
    cor = bar_color(pct_85)
    badge_html = f'<span class="network-badge">{badge}</span>' if badge else ""
    return f"""
    <div class="progress-wrapper">
        <div class="progress-store-name">{badge_html}{nome}</div>
        <div class="progress-info">
            <span>{formatar_brl(vendido)} vendido</span>
            <span><b style="color:{cor}">{pct_85:.1f}%</b> da meta 85%</span>
        </div>
        <div class="progress-bar-bg">
            <div class="progress-bar-fill"
                 style="width:{pct_85}%;background:{cor};">
            </div>
        </div>
        <div class="progress-info" style="margin-top:0.3rem;">
            <span>Meta 85%: {formatar_brl(meta_85)}</span>
            <span>Meta 100%: {formatar_brl(meta_100)} ({pct_100:.0f}%)</span>
        </div>
    </div>"""

def ranking_html(df_rank, col_nome, col_loja=None):
    html = ""
    for i, row in enumerate(df_rank.itertuples(), 1):
        emoji, cls = rank_medal(i)
        nome  = getattr(row, col_nome)
        valor = row.Valor_Liquido
        loja_sub = f'<div class="rank-store">{getattr(row, col_loja)}</div>' if col_loja else ""
        html += f"""
        <div class="ranking-row">
            <div class="rank-pos {cls}">{emoji}</div>
            <div class="rank-name">{nome}{loja_sub}</div>
            <div class="rank-value">{formatar_brl(valor)}</div>
        </div>"""
    return html

# ─────────────────────────────────────────────
# HEADER
# ─────────────────────────────────────────────
st.markdown("""
<div class="main-header">
    <h1>📱 CASA DO CELULAR</h1>
    <p>Central de Performance · Desafio Maio 2026</p>
</div>
""", unsafe_allow_html=True)

# ─────────────────────────────────────────────
# UPLOAD + SIDEBAR
# ─────────────────────────────────────────────
with st.sidebar:
    st.markdown("### ⚙️ Configurações")
    uploaded = st.file_uploader("Subir CSV de vendas", type=["csv"])
    sep = st.selectbox("Separador do CSV", [";", ",", "|"], index=0)
    st.markdown("---")
    st.markdown("**Filtro de Rede / Loja**")
    opcao_rede = st.selectbox("Rede", ["Todas"] + list(REDES.keys()))
    todas_lojas = sorted(METAS_MAIO.keys())
    lojas_da_rede = REDES.get(opcao_rede, todas_lojas) if opcao_rede != "Todas" else todas_lojas
    opcao_loja = st.selectbox("Loja específica", ["Todas"] + lojas_da_rede)
    st.markdown("---")
    st.caption(f"Prazo do desafio: **24/05/2026**")
    dias_restantes = (PRAZO_META - date.today()).days
    st.caption(f"Dias restantes: **{max(dias_restantes, 0)}**")

# ─────────────────────────────────────────────
# SEM UPLOAD
# ─────────────────────────────────────────────
if not uploaded:
    st.markdown("""
    <div class="upload-hint">
        <h2>📂</h2>
        <p>Suba o CSV pelo menu lateral para carregar os dados.<br>
        <small>Colunas esperadas: <b>Data · Valor · Status · Loja · Vendedor</b></small></p>
    </div>
    """, unsafe_allow_html=True)
    st.stop()

# ─────────────────────────────────────────────
# LEITURA E TRATAMENTO DO CSV
# ─────────────────────────────────────────────
try:
    df = pd.read_csv(uploaded, sep=sep, dtype=str)
    df.columns = df.columns.str.strip()

    # Normaliza nomes de colunas (case insensitive)
    col_map = {}
    for c in df.columns:
        col_map[c.lower().strip()] = c
    for esperado in ["data", "valor", "status", "loja", "vendedor"]:
        if esperado not in [x.lower() for x in df.columns]:
            st.error(f"❌ Coluna **'{esperado}'** não encontrada. Colunas no arquivo: {list(df.columns)}")
            st.stop()

    df.columns = [c.lower().strip() for c in df.columns]
    df["data"]   = pd.to_datetime(df["data"], dayfirst=True, errors="coerce")
    df["valor"]  = (df["valor"]
                    .str.replace("R$", "", regex=False)
                    .str.replace(".", "", regex=False)
                    .str.replace(",", ".", regex=False)
                    .str.strip())
    df["valor"]  = pd.to_numeric(df["valor"], errors="coerce").fillna(0)

    # Venda Líquida
    df["eh_negativo"] = df["status"].str.lower().str.strip().isin(STATUS_NEGATIVO)
    df["valor_liquido"] = df.apply(
        lambda r: -abs(r["valor"]) if r["eh_negativo"] else abs(r["valor"]), axis=1
    )

    df = df.dropna(subset=["data"])

except Exception as e:
    st.error(f"Erro ao processar CSV: {e}")
    st.stop()

# ─────────────────────────────────────────────
# FILTROS
# ─────────────────────────────────────────────
hoje     = date.today()
mes_ref  = 5   # Maio
ano_ref  = 2026

df_mes = df[(df["data"].dt.month == mes_ref) & (df["data"].dt.year == ano_ref)].copy()
df_dia = df[df["data"].dt.date == hoje].copy()

# Aplicar filtro de rede / loja
if opcao_loja != "Todas":
    df_mes = df_mes[df_mes["loja"] == opcao_loja]
    df_dia = df_dia[df_dia["loja"] == opcao_loja]
elif opcao_rede != "Todas":
    df_mes = df_mes[df_mes["loja"].isin(lojas_da_rede)]
    df_dia = df_dia[df_dia["loja"].isin(lojas_da_rede)]

# ─────────────────────────────────────────────
# ABAS
# ─────────────────────────────────────────────
tab1, tab2 = st.tabs(["🚀  Vendas do Dia", "📅  Performance Mensal"])

# ══════════════════════════════════════════════
# ABA 1 — VENDAS DO DIA
# ══════════════════════════════════════════════
with tab1:
    venda_dia     = df_dia["valor_liquido"].sum()
    qtd_vendas    = df_dia[~df_dia["eh_negativo"]].shape[0]
    qtd_cancelam  = df_dia[df_dia["eh_negativo"]].shape[0]
    ticket_medio  = (df_dia[~df_dia["eh_negativo"]]["valor_liquido"].mean()
                     if qtd_vendas > 0 else 0)

    st.markdown(f'<div class="section-title">📆 Resultado de Hoje — {hoje.strftime("%d/%m/%Y")}</div>',
                unsafe_allow_html=True)

    c1, c2, c3, c4 = st.columns(4)
    cards = [
        (c1, "Venda Líquida", formatar_brl(venda_dia), "success" if venda_dia > 0 else "danger", "acumulado hoje"),
        (c2, "Qtd. Vendas",   str(qtd_vendas),         "",        "transações aprovadas"),
        (c3, "Cancelamentos", str(qtd_cancelam),        "danger" if qtd_cancelam > 0 else "", "devoluções + cancelam."),
        (c4, "Ticket Médio",  formatar_brl(ticket_medio), "",     "por venda aprovada"),
    ]
    for col, label, val, cls, sub in cards:
        with col:
            st.markdown(f"""
            <div class="metric-card">
                <div class="label">{label}</div>
                <div class="value {cls}">{val}</div>
                <div class="sub">{sub}</div>
            </div>""", unsafe_allow_html=True)

    # Ranking vendedores do dia
    st.markdown('<div class="section-title">🏆 Ranking do Dia</div>', unsafe_allow_html=True)

    if df_dia.empty:
        st.info("Nenhuma venda registrada hoje no filtro selecionado.")
    else:
        rank_dia = (df_dia.groupby(["vendedor", "loja"])["valor_liquido"]
                    .sum()
                    .reset_index()
                    .rename(columns={"valor_liquido": "Valor_Liquido"})
                    .sort_values("Valor_Liquido", ascending=False)
                    .head(15))
        st.markdown(ranking_html(rank_dia, "vendedor", "loja"), unsafe_allow_html=True)

    # Vendas por loja — dia
    st.markdown('<div class="section-title">🏪 Lojas — Hoje</div>', unsafe_allow_html=True)
    if not df_dia.empty:
        por_loja_dia = (df_dia.groupby("loja")["valor_liquido"]
                        .sum().reset_index()
                        .rename(columns={"valor_liquido": "Valor_Liquido"})
                        .sort_values("Valor_Liquido", ascending=False))
        st.markdown(ranking_html(por_loja_dia, "loja"), unsafe_allow_html=True)

# ══════════════════════════════════════════════
# ABA 2 — PERFORMANCE MENSAL
# ══════════════════════════════════════════════
with tab2:
    st.markdown('<div class="section-title">🎯 Desafio 85% — por Rede</div>', unsafe_allow_html=True)

    # Progresso por rede
    for rede, lojas in REDES.items():
        # Filtra conforme seleção
        if opcao_rede != "Todas" and rede != opcao_rede:
            continue
        lojas_filtro = [opcao_loja] if opcao_loja != "Todas" else lojas
        vendido_rede = df_mes[df_mes["loja"].isin(lojas_filtro)]["valor_liquido"].sum()
        st.markdown(progress_html(
            rede, vendido_rede,
            METAS_REDE_85[rede],
            META_REDE_100[rede],
        ), unsafe_allow_html=True)

    # Progresso por loja
    st.markdown('<div class="section-title">🏪 Progresso por Loja</div>', unsafe_allow_html=True)

    lojas_exibir = [opcao_loja] if opcao_loja != "Todas" else lojas_da_rede
    for loja in lojas_exibir:
        vendido_loja = df_mes[df_mes["loja"] == loja]["valor_liquido"].sum()
        meta_loja    = METAS_MAIO.get(loja, 0)
        meta_85      = meta_loja * 0.85
        # descobre rede
        rede_loja = next((r for r, ls in REDES.items() if loja in ls), "")
        badge = rede_loja.split("—")[0].strip() if rede_loja else ""
        st.markdown(progress_html(loja, vendido_loja, meta_85, meta_loja, badge),
                    unsafe_allow_html=True)

    # Ranking mensal de vendedores
    st.markdown('<div class="section-title">🥇 Grande Ranking — Mês</div>', unsafe_allow_html=True)

    if df_mes.empty:
        st.info("Sem dados no mês para o filtro selecionado.")
    else:
        rank_mes = (df_mes[~df_mes["eh_negativo"]]
                    .groupby(["vendedor", "loja"])["valor_liquido"]
                    .sum().reset_index()
                    .rename(columns={"valor_liquido": "Valor_Liquido"})
                    .sort_values("Valor_Liquido", ascending=False)
                    .head(20))
        st.markdown(ranking_html(rank_mes, "vendedor", "loja"), unsafe_allow_html=True)

    # Totalizador mensal
    st.markdown('<div class="section-title">📊 Resumo Geral do Mês</div>', unsafe_allow_html=True)

    total_mes   = df_mes["valor_liquido"].sum()
    total_meta  = sum(METAS_MAIO[l] for l in lojas_da_rede if l in METAS_MAIO) if opcao_loja == "Todas" \
                  else METAS_MAIO.get(opcao_loja, 0)
    total_85    = total_meta * 0.85
    pct_total   = total_mes / total_85 * 100 if total_85 else 0
    faltante    = max(total_85 - total_mes, 0)
    dias_rest   = max((PRAZO_META - hoje).days, 0)
    meta_diaria = faltante / dias_rest if dias_rest > 0 else 0

    c1, c2, c3, c4 = st.columns(4)
    cards_mes = [
        (c1, "Vendido no Mês",   formatar_brl(total_mes),    "success" if pct_total >= 85 else "",    "venda líquida acum."),
        (c2, "Meta 85%",         formatar_brl(total_85),     "",                                       "até 24/05"),
        (c3, "Faltante",         formatar_brl(faltante),     "danger" if faltante > 0 else "success",  "para bater os 85%"),
        (c4, "Meta/Dia Nec.",    formatar_brl(meta_diaria),  "danger" if meta_diaria > 0 else "success","pelos próx. dias"),
    ]
    for col, label, val, cls, sub in cards_mes:
        with col:
            st.markdown(f"""
            <div class="metric-card">
                <div class="label">{label}</div>
                <div class="value {cls}">{val}</div>
                <div class="sub">{sub}</div>
            </div>""", unsafe_allow_html=True)

    # Dados brutos
    with st.expander("🔍 Ver dados brutos para conferência"):
        st.dataframe(
            df_mes[["data", "loja", "vendedor", "status", "valor", "valor_liquido"]]
            .sort_values("data", ascending=False),
            use_container_width=True,
        )
