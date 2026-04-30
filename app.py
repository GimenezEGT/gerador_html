import streamlit as st
import pandas as pd

# ==========================================
# CONFIGURAÇÕES DA PÁGINA
# ==========================================
st.set_page_config(page_title="Gerador de HTML - Kits", page_icon="🧬", layout="wide")

# ==========================================
# FUNÇÕES AUXILIARES
# ==========================================
def _safe_str(x) -> str:
    """Converte para string sem 'nan'."""
    if pd.isna(x):
        return ""
    s = str(x).strip()
    return "" if s.lower() == "nan" else s

def _p_helvetica(texto: str) -> str:
    return f'<p><span style="font-family: helvetica;"> {texto} </span></p>'

def _split_reagentes(reagentes_raw: str) -> list:
    """Quebra por ';' e remove itens vazios."""
    if not reagentes_raw:
        return []
    return [r.strip() for r in str(reagentes_raw).split(";") if r.strip()]

# ==========================================
# LÓGICA: KITS PADRÃO (Agrupado por Produto)
# ==========================================
def processar_kits_padrao(df):
    TEMPLATE_CURTO = (
        "<p><b> Finalidade: </b></p> \n"
        "<p> {finalidade} </p> \n"
        "<p><b> Método: </b></p> \n"
        "<p> {metodo} </p> \n"
        "<p><b> Armazenamento: </b></p> \n"
        "<p> {armazenamento} </p> \n"
    )

    TEMPLATE_LONGO_BASE = (
        "<h2><strong> CARACTERÍSTICAS </strong></h2>\n"
        "{caracteristicas_html}\n"
        "<hr />\n"
        "<h2><strong> NÚMERO DE TESTES </strong></h2>\n"
        "<p><span style=\"font-family: helvetica;\"> {numero_testes} </span></p>\n"
        "<hr />\n"
        "<h2><strong> APRESENTAÇÃO </strong></h2>\n"
        "{apresentacoes_html}\n"
    )

    colunas_obrigatorias = [
        "produto", "finalidade", "metodo", "armazenamento", "tipo_amostra",
        "comprimento_onda", "sensibilidade", "linearidade", "numero_testes",
        "apresentacao", "reagentes"
    ]
    
    faltando = [c for c in colunas_obrigatorias if c not in df.columns]
    if faltando:
        st.error(f"Erro: As seguintes colunas estão faltando na planilha: {', '.join(faltando)}")
        return None

    saida_total = ""
    for produto, g in df.groupby("produto", sort=False):
        first = g.iloc[0]

        finalidade = _safe_str(first["finalidade"])
        metodo = _safe_str(first["metodo"])
        armazenamento = _safe_str(first["armazenamento"])
        tipo_amostra = _safe_str(first["tipo_amostra"])
        comprimento_onda = _safe_str(first["comprimento_onda"])
        sensibilidade = _safe_str(first["sensibilidade"])
        linearidade = _safe_str(first["linearidade"])
        numero_testes = _safe_str(first["numero_testes"])

        html_curto = TEMPLATE_CURTO.format(
            finalidade=finalidade, metodo=metodo, armazenamento=armazenamento
        )

        caracteristicas = []
        if tipo_amostra: caracteristicas.append(_p_helvetica(f"Tipo de amostra: {tipo_amostra}"))
        if comprimento_onda: caracteristicas.append(_p_helvetica(f"Comprimento de onda: {comprimento_onda}"))
        if sensibilidade: caracteristicas.append(_p_helvetica(f"Sensibilidade: {sensibilidade}"))
        if linearidade: caracteristicas.append(_p_helvetica(f"Linearidade: {linearidade}"))
        caracteristicas_html = "\n".join(caracteristicas).strip()

        apresentacoes_html_parts = []
        for _, row in g.iterrows():
            apresentacao = _safe_str(row["apresentacao"])
            reagentes_raw = _safe_str(row["reagentes"])

            if apresentacao:
                apresentacoes_html_parts.append(f"<h3><strong> {apresentacao}</strong></h3>")
            for reagente in _split_reagentes(reagentes_raw):
                apresentacoes_html_parts.append(_p_helvetica(reagente))

        apresentacoes_html = "\n".join(apresentacoes_html_parts).strip()

        html_longo = TEMPLATE_LONGO_BASE.format(
            caracteristicas_html=caracteristicas_html,
            numero_testes=numero_testes,
            apresentacoes_html=apresentacoes_html
        )

        saida_total += (
            "==============================\n"
            f"{produto}\n"
            "==============================\n\n"
            "[BLOCO CURTO]\n"
            f"{html_curto}\n\n"
            "[BLOCO LONGO]\n"
            f"{html_longo}\n\n"
        )
    return saida_total

# ==========================================
# LÓGICA: KITS PCR (Linha por linha)
# ==========================================
def processar_kits_pcr(df):
    TEMPLATE_CURTO = """<p><b> Finalidade: </b></p>
<p>{finalidade}</p>
<p><b> Método: </b></p>
<p>PCR em tempo real</p>
<p><b> Armazenagem: </b></p>
<p>{armazenagem}</p>
<p><b> Transporte: </b></p>
<p>{transporte}</p>
<p><b></b></p>
"""

    TEMPLATE_LONGO_BASE = """<h2><strong>CARACTERÍSTICAS</strong></h2>
<p><span style="font-family: helvetica;">Tipos de amostras: {tipos_amostras}</span></p>
<p><span style="font-family: helvetica;">Faixa de detecção: {faixa_deteccao}</span></p>
<p><span style="font-family: helvetica;">Volume total da reação: {volume_total}</span></p>
<p><span style="font-family: helvetica;">Volume de DNA por reação: {volume_dna}</span></p>
<hr />
<h2><strong>NÚMERO DE TESTES</strong></h2>
<p><span style="font-family: helvetica;">{numero_testes}</span></p>
<hr />
<h2><strong>APRESENTAÇÃO</strong></h2>
<h3><strong>{apresentacao}</strong></h3>
{reagentes_html}
"""
    colunas_obrigatorias = [
        "nome_kit", "finalidade", "numero_testes", "apresentacao", "reagentes",
        "armazenagem", "transporte", "tipos_amostras", "faixa_deteccao", 
        "volume_total", "volume_dna"
    ]
    
    faltando = [c for c in colunas_obrigatorias if c not in df.columns]
    if faltando:
        st.error(f"Erro: As seguintes colunas estão faltando na planilha: {', '.join(faltando)}")
        return None

    saida_total = ""
    for _, linha in df.iterrows():
        nome_kit = _safe_str(linha.get("nome_kit", ""))
        finalidade = _safe_str(linha.get("finalidade", ""))
        numero_testes = _safe_str(linha.get("numero_testes", ""))
        apresentacao = _safe_str(linha.get("apresentacao", ""))
        reagentes_raw = _safe_str(linha.get("reagentes", ""))
        armazenagem = _safe_str(linha.get("armazenagem", ""))
        transporte = _safe_str(linha.get("transporte", ""))
        tipos_amostras = _safe_str(linha.get("tipos_amostras", ""))
        faixa_deteccao = _safe_str(linha.get("faixa_deteccao", ""))
        volume_total = _safe_str(linha.get("volume_total", ""))
        volume_dna = _safe_str(linha.get("volume_dna", ""))

        reagentes_lista = _split_reagentes(reagentes_raw)
        reagentes_html = "\n".join([f'<p><span style="font-family: helvetica;"> {r}</span></p>' for r in reagentes_lista])

        html_curto = TEMPLATE_CURTO.format(
            finalidade=finalidade, armazenagem=armazenagem, transporte=transporte
        )

        html_longo = TEMPLATE_LONGO_BASE.format(
            tipos_amostras=tipos_amostras, faixa_deteccao=faixa_deteccao,
            volume_total=volume_total, volume_dna=volume_dna,
            numero_testes=numero_testes, apresentacao=apresentacao,
            reagentes_html=reagentes_html
        )

        saida_total += (
            f"==============================\n"
            f"{nome_kit}\n"
            f"==============================\n\n"
            f"[BLOCO CURTO]\n{html_curto}\n"
            f"[BLOCO LONGO]\n{html_longo}\n\n"
        )
    return saida_total

# ==========================================
# INTERFACE DO USUÁRIO (STREAMLIT)
# ==========================================
st.title("🧬 Gerador de HTML - Páginas de Produto")
st.markdown("Selecione o tipo de linha de produto e faça o upload da planilha correspondente.")

# Sidebar / Área de seleção
tipo_produto = st.radio(
    "1. Selecione o tipo de arquivo:",
    ("Kits Padrão (Agrupamento por Produto)", "Kits PCR (Linha por Linha)"),
    horizontal=True
)

# Área de Upload
arquivo_upado = st.file_uploader("2. Selecione o arquivo Excel (.xlsx)", type=["xlsx"])

if arquivo_upado is not None:
    try:
        df = pd.read_excel(arquivo_upado)
        
        with st.spinner("Gerando códigos HTML..."):
            if tipo_produto == "Kits Padrão (Agrupamento por Produto)":
                resultado_html = processar_kits_padrao(df)
            else:
                resultado_html = processar_kits_pcr(df)
        
        if resultado_html:
            st.success("✅ Códigos gerados com sucesso!")
            
            # Divide a tela para mostrar prévia e botão lado a lado
            col1, col2 = st.columns([1, 1])
            
            with col1:
                st.download_button(
                    label="📥 Baixar Arquivo .txt Completo",
                    data=resultado_html,
                    file_name="blocos_html_gerados.txt",
                    mime="text/plain",
                    use_container_width=True
                )
                
            st.markdown("### Prévia do Código")
            # Mostra apenas os primeiros 1500 caracteres para não travar a tela
            previa = resultado_html[:1500] + "\n\n... [Arquivo completo disponível no download]"
            st.code(previa, language='html')

    except Exception as e:
        st.error(f"Ocorreu um erro inesperado ao processar o arquivo: {e}")