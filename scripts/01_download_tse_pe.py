# ==============================================================================
# PROJETO FBD 2026.2 - GRUPO 06: DIGA LÁ MEU CANDIDATO!
# Ferramenta Auxiliar: Gemini
# Link público da conversa de geração: https://share.gemini.google/bJw1Yfa5dF94
# ==============================================================================

"""
Módulo de Extração de Microdados Oficiais (TSE 2024 - Escopo PE)
Projeto de Banco de Dados: Patrimônio, Financiamento e Sucesso Eleitoral

Objetivo:
    - Baixar os pacotes oficiais de 2024 (candidaturas, bens e receitas de campanha).
    - Extrair para 'data/staging' apenas as partições brutas oficiais de Pernambuco (*_PE.csv)
      e os manuais/documentações fornecidos pelo TSE, preservando o conteúdo original (as-is).
    - Registrar metadados e rastreabilidade da extração em 'data/staging/metadados_carga.txt'.
"""

import os
import zipfile
import io
import datetime
from curl_cffi import requests

# Resolução de diretórios: funciona rodando da raiz ou de dentro de scripts/
SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
BASE_DIR = os.path.dirname(SCRIPT_DIR) if os.path.basename(SCRIPT_DIR) == "scripts" else SCRIPT_DIR
STAGING_DIR = os.path.join(BASE_DIR, "data", "staging")

URLS = {
    "consulta_cand": "https://cdn.tse.jus.br/estatistica/sead/odsele/consulta_cand/consulta_cand_2024.zip",
    "bem_candidato": "https://cdn.tse.jus.br/estatistica/sead/odsele/bem_candidato/bem_candidato_2024.zip",
    "receitas_candidatos": "https://cdn.tse.jus.br/estatistica/sead/odsele/prestacao_contas/prestacao_de_contas_eleitorais_candidatos_2024.zip",
}


def setup_ambiente():
    """Garante a existência do diretório data/staging."""
    os.makedirs(STAGING_DIR, exist_ok=True)


def baixar_e_extrair_particao_pe(nome_origem: str, url: str, registros_log: list):
    """
    Baixa o arquivo compactado em memória contornando o WAF/TLS
    e extrai na íntegra apenas a partição oficial de PE e documentos.
    """
    print(f"[*] Iniciando download: {nome_origem}...")
    try:
        response = requests.get(url, impersonate="chrome", timeout=300)
        response.raise_for_status()

        tamanho_mb = len(response.content) / (1024 * 1024)
        print(f"    Download concluído ({tamanho_mb:.2f} MB). Localizando arquivos brutos de PE...")

        with zipfile.ZipFile(io.BytesIO(response.content)) as z:
            for member in z.infolist():
                nome_arquivo = os.path.basename(member.filename)
                if not nome_arquivo:
                    continue

                nome_lower = nome_arquivo.lower()

                # Critério de seleção: partição oficial de Pernambuco ou documentação técnica
                eh_dados_pe = nome_lower.endswith("_pe.csv")
                eh_documentacao = any(
                    nome_lower.endswith(ext) for ext in [".pdf", ".txt", ".odt", ".docx"]
                ) or "leiame" in nome_lower or "dicionario" in nome_lower

                if eh_dados_pe or eh_documentacao:
                    caminho_saida = os.path.join(STAGING_DIR, nome_arquivo)

                    # Extração binária direta sem qualquer manipulação ou decodificação
                    with z.open(member) as source, open(caminho_saida, "wb") as target:
                        target.write(source.read())

                    tamanho_kb = os.path.getsize(caminho_saida) / 1024
                    registros_log.append({
                        "origem": nome_origem,
                        "arquivo": nome_arquivo,
                        "tamanho_kb": f"{tamanho_kb:.2f} KB",
                        "status": "Extraído na íntegra (raw)"
                    })
                    print(f"    [+] Salvo: {nome_arquivo} ({tamanho_kb:.1f} KB)")

    except Exception as e:
        print(f"    [!] Falha ao processar {nome_origem}: {e}")
        registros_log.append({
            "origem": nome_origem,
            "arquivo": "N/A",
            "tamanho_kb": "0",
            "status": f"Erro: {str(e)}"
        })


def gerar_log_auditoria(registros_log: list):
    """Registra os metadados de carga em metadados_carga.txt."""
    caminho_log = os.path.join(STAGING_DIR, "metadados_carga.txt")
    agora = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    with open(caminho_log, "w", encoding="utf-8") as f:
        f.write("=" * 80 + "\n")
        f.write("LOG DE RASTREABILIDADE DA EXTRAÇÃO (DADOS BRUTOS - TSE 2024 / PE)\n")
        f.write(f"Data e Hora da Execução: {agora}\n")
        f.write(f"Destino da Staging: {STAGING_DIR}\n")
        f.write("=" * 80 + "\n\n")

        f.write(f"{'ORIGEM':<22} | {'ARQUIVO':<45} | {'TAMANHO':<12} | STATUS\n")
        f.write("-" * 95 + "\n")
        for reg in registros_log:
            f.write(
                f"{reg['origem']:<22} | {reg['arquivo']:<45} | {reg['tamanho_kb']:<12} | {reg['status']}\n"
            )

    print(f"\n[v] Metadados de auditoria gerados em: {caminho_log}")


def main():
    setup_ambiente()
    registros_log = []

    for nome_origem, url in URLS.items():
        baixar_e_extrair_particao_pe(nome_origem, url, registros_log)

    gerar_log_auditoria(registros_log)


if __name__ == "__main__":
    main()