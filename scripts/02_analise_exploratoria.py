# ==============================================================================
# PROJETO FBD 2026.2 - GRUPO 06: DIGA LÁ MEU CANDIDATO!
# Ferramenta Auxiliar: Gemini
# Link público da conversa de geração: https://share.gemini.google/bJw1Yfa5dF94
# ==============================================================================

"""
Módulo de Auditoria de Qualidade, Integridade e Dicionários de Dados
Projeto de Banco de Dados: Patrimônio, Financiamento e Sucesso Eleitoral (TSE 2024 - PE)

Objetivo:
    - Ler os 3 CSVs brutos de PE da pasta 'data/staging' com encoding Latin-1 e separador ';'.
    - Auditar anomalias de qualidade (valores sentinela, nulos, tipagem de moedas).
    - Avaliar a Integridade Referencial da chave 'SQ_CANDIDATO' em:
        * Candidatos x Bens Declarados
        * Candidatos x Receitas de Financiamento
    - Gerar os dicionários de dados automáticos em 'docs/':
        * dicionario_candidatos.md
        * dicionario_bens.md
        * dicionario_receitas.md
"""

import os
import glob
import pandas as pd

# Resolução de diretórios: detecta se está rodando da raiz ou de dentro de scripts/  # [ALTERADO 2026-12 reorganização: scripts/ agora fica na raiz; BASE_DIR = raiz do repositório]
SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
BASE_DIR = os.path.dirname(SCRIPT_DIR) if os.path.basename(SCRIPT_DIR) == "scripts" else SCRIPT_DIR
STAGING_DIR = os.path.join(BASE_DIR, "data", "staging")
DOCS_DIR = os.path.join(BASE_DIR, "docs", "modelagem")  # [ALTERADO 2026-12 reorganização: era "docs"; dicionários gerados passam a ficar em docs/modelagem]

SENTINELAS = [
    "#NULO#", "#NE#", "NÃO INFORMADO", "NAO INFORMADO",
    "-1", "-3", "-4", "-", ""
]


def encontrar_arquivo(padrao_termo: str) -> str:
    """Busca o arquivo CSV de Pernambuco correspondente na pasta staging."""
    padrao = os.path.join(STAGING_DIR, f"*{padrao_termo}*PE.csv")
    arquivos = glob.glob(padrao)
    if not arquivos:
        # Tenta sem o sufixo _PE caso o nome venha com estrutura ligeiramente diferente
        padrao_geral = os.path.join(STAGING_DIR, f"*{padrao_termo}*.csv")
        arquivos = glob.glob(padrao_geral)
        if not arquivos:
            raise FileNotFoundError(f"Nenhum arquivo encontrado com o padrão: {padrao}")
    return arquivos[0]


def carregar_dados(caminho_csv: str) -> pd.DataFrame:
    """Carrega o CSV preservando valores textuais para inspeção de sentinelas."""
    print(f"[*] Lendo: {os.path.basename(caminho_csv)}...")
    return pd.read_csv(
        caminho_csv,
        sep=";",
        encoding="latin1",
        dtype=str,
        low_memory=False
    )


def auditar_qualidade(df: pd.DataFrame, nome_dataset: str):
    """Exibe no terminal o diagnóstico de qualidade dos atributos."""
    print("\n" + "=" * 65)
    print(f"DIAGNÓSTICO DE QUALIDADE: {nome_dataset}")
    print("=" * 65)
    print(f"Total de Registros: {len(df):,}")
    print(f"Total de Colunas: {len(df.columns)}")

    colunas_com_sentinela = {}
    for col in df.columns:
        contagem = df[col].isin(SENTINELAS).sum() + df[col].isna().sum()
        if contagem > 0:
            colunas_com_sentinela[col] = contagem

    print(f"Colunas com valores ausentes/sentinela: {len(colunas_com_sentinela)}")
    amostra = sorted(colunas_com_sentinela.items(), key=lambda x: x[1], reverse=True)[:5]
    for col, qtd in amostra:
        pct = (qtd / len(df)) * 100
        print(f"  - {col}: {qtd:,} ocorrências ({pct:.1f}%)")


def auditar_campo_monetario(df: pd.DataFrame, coluna: str, contexto: str):
    """Audita formatação monetária e calcula o montante acumulado."""
    print(f"\n[*] Auditando coluna de moeda '{coluna}' ({contexto})...")
    if coluna not in df.columns:
        print(f"    [!] Coluna {coluna} não encontrada.")
        return

    serie_limpa = df[coluna].fillna("0").str.replace(",", ".", regex=False)
    valores_numericos = pd.to_numeric(serie_limpa, errors="coerce")
    invalidos = valores_numericos.isna().sum()

    print(f"    - Conversões numéricas válidas: {(len(df) - invalidos):,}")
    print(f"    - Formatações corrompidas/inválidas: {invalidos:,}")
    print(f"    - Volume financeiro total: R$ {valores_numericos.sum():,.2f}")


def verificar_integridade(df_pai: pd.DataFrame, df_filho: pd.DataFrame, nome_relacao: str):
    """Verifica a integridade referencial da FK SQ_CANDIDATO."""
    print("\n" + "=" * 65)
    print(f"INTEGRIDADE REFERENCIAL: Candidatos x {nome_relacao} (SQ_CANDIDATO)")
    print("=" * 65)

    cands_pai = set(df_pai["SQ_CANDIDATO"].dropna().unique())
    cands_filho = set(df_filho["SQ_CANDIDATO"].dropna().unique())

    print(f"Candidatos registrados na tabela principal: {len(cands_pai):,}")
    print(f"Candidatos com registros em {nome_relacao}: {len(cands_filho):,}")

    orfas = cands_filho - cands_pai
    if len(orfas) == 0:
        print(f"  [v] SUCESSO: 100% dos registros de '{nome_relacao}' apontam para candidatos válidos.")
    else:
        print(f"  [X] ALERTA: {len(orfas)} candidatos em '{nome_relacao}' não constam na tabela pai.")


def gerar_dicionario_markdown(df: pd.DataFrame, nome_arquivo_saida: str, titulo: str):
    """Gera o dicionário de dados detalhado em Markdown na pasta docs/."""
    os.makedirs(DOCS_DIR, exist_ok=True)
    caminho_md = os.path.join(DOCS_DIR, nome_arquivo_saida)

    with open(caminho_md, "w", encoding="utf-8") as f:
        f.write(f"# Dicionário de Dados: {titulo}\n\n")
        f.write(f"- **Total de Linhas:** {len(df):,}\n")
        f.write(f"- **Total de Atributos:** {len(df.columns)}\n\n")
        f.write("| Coluna | Tipo SQL Recomendado | % Nulos/Sentinelas | Exemplo de Dado |\n")
        f.write("| :--- | :---: | :---: | :--- |\n")

        for col in df.columns:
            qtd_nulos = df[col].isin(SENTINELAS).sum() + df[col].isna().sum()
            pct_nulos = (qtd_nulos / len(df)) * 100

            validos = df[~df[col].isin(SENTINELAS) & df[col].notna()][col]
            exemplo = str(validos.iloc[0]) if not validos.empty else "N/A"
            exemplo_sanitizado = exemplo.replace("|", "\\|").replace("\n", " ")[:35]

            # Mapeamento prévio de tipagem para banco relacional
            tipo = "VARCHAR"
            if col.startswith("VR_") or "VALOR" in col:
                tipo = "DECIMAL(15,2)"
            elif col.startswith("DT_") or "DATA" in col:
                tipo = "DATE"
            elif col.startswith("CD_") or col.startswith("NR_") or col.startswith("SQ_"):
                tipo = "BIGINT"

            f.write(f"| `{col}` | {tipo} | {pct_nulos:.1f}% | `{exemplo_sanitizado}` |\n")

    print(f"[v] Dicionário exportado: {caminho_md}")


def main():
    try:
        csv_cand = encontrar_arquivo("consulta_cand")
        csv_bens = encontrar_arquivo("bem_candidato")
        csv_receitas = encontrar_arquivo("receitas_candidatos")
    except FileNotFoundError as err:
        print(f"[!] Erro ao localizar arquivos brutos: {err}")
        print("    Execute o script '01_download_tse_pe.py' primeiro.")
        return

    # 1. Carregamento dos dados
    df_cand = carregar_dados(csv_cand)
    df_bens = carregar_dados(csv_bens)
    df_receitas = carregar_dados(csv_receitas)

    # 2. Diagnóstico de Qualidade
    auditar_qualidade(df_cand, "Candidatos 2024 (PE)")
    auditar_qualidade(df_bens, "Bens Declarados 2024 (PE)")
    auditar_qualidade(df_receitas, "Receitas de Campanha 2024 (PE)")

    # 3. Auditoria de Valores Monetários
    auditar_campo_monetario(df_bens, "VR_BEM_CANDIDATO", "Patrimônio Pessoal")
    auditar_campo_monetario(df_receitas, "VR_RECEITA", "Financiamento de Campanha")

    # 4. Checagem de Integridade Referencial (FK -> SQ_CANDIDATO)
    verificar_integridade(df_cand, df_bens, "Bens")
    verificar_integridade(df_cand, df_receitas, "Receitas")

    # 5. Geração dos 3 Dicionários em Markdown
    gerar_dicionario_markdown(df_cand, "dicionario_candidatos.md", "Perfil dos Candidatos 2024 (PE)")
    gerar_dicionario_markdown(df_bens, "dicionario_bens.md", "Declaração de Bens dos Candidatos 2024 (PE)")
    gerar_dicionario_markdown(df_receitas, "dicionario_receitas.md", "Receitas e Financiamento Eleitoral 2024 (PE)")


if __name__ == "__main__":
    main()