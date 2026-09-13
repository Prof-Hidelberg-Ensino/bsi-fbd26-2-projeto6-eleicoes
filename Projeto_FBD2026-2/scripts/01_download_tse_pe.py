# ==============================================================================
# PROJETO FBD 2026.2 - GRUPO 06: DIGA LÁ MEU CANDIDATO!
# Ferramenta Auxiliar: Gemini
# Link público da conversa de geração: https://share.gemini.google/bJw1Yfa5dF94
# ==============================================================================

"""
Módulo de Extração e Ingestão de Microdados Eleitorais (TSE 2024 - PE)
"""

import os
import zipfile
import io
import datetime
from curl_cffi import requests

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
STAGING_DIR = os.path.join(BASE_DIR, "../data", "staging")

URLS = {
    "consulta_cand": "https://cdn.tse.jus.br/estatistica/sead/odsele/consulta_cand/consulta_cand_2024.zip",
    "bem_candidato": "https://cdn.tse.jus.br/estatistica/sead/odsele/bem_candidato/bem_candidato_2024.zip",
}


def setup_ambiente():
    """Garante a existência da pasta data/staging."""
    os.makedirs(STAGING_DIR, exist_ok=True)


def download_e_extrair(tipo: str, url: str, registros_log: list):
    """
    Baixa o arquivo em memória burlando o TLS fingerprinting (WAF/Cloudflare)
    e extrai apenas os CSVs de PE e documentações.
    """
    print(f"[*] Iniciando download: {tipo}...")

    try:
        # impersonate="chrome" imita a impressão TLS e HTTP/2 exata do navegador
        response = requests.get(url, impersonate="chrome", timeout=120)
        response.raise_for_status()

        tamanho_mb = len(response.content) / (1024 * 1024)
        print(f"    Download concluído ({tamanho_mb:.2f} MB). Descompactando...")

        with zipfile.ZipFile(io.BytesIO(response.content)) as z:
            for member in z.infolist():
                nome_arquivo = member.filename
                nome_lower = nome_arquivo.lower()

                eh_dados_pe = nome_lower.endswith("_pe.csv")
                eh_documentacao = any(
                    nome_lower.endswith(ext) for ext in [".pdf", ".txt", ".odt", ".docx"]
                ) or "leiame" in nome_lower or "dicionario" in nome_lower

                if eh_dados_pe or eh_documentacao:
                    caminho_saida = os.path.join(STAGING_DIR, os.path.basename(nome_arquivo))
                    with z.open(member) as source, open(caminho_saida, "wb") as target:
                        target.write(source.read())

                    tamanho_kb = os.path.getsize(caminho_saida) / 1024
                    registros_log.append({
                        "origem": tipo,
                        "arquivo": os.path.basename(nome_arquivo),
                        "tamanho_kb": f"{tamanho_kb:.2f} KB",
                        "status": "Extraído com sucesso"
                    })
                    print(f"    [+] Extraído: {os.path.basename(nome_arquivo)} ({tamanho_kb:.1f} KB)")

    except Exception as e:
        print(f"    [!] Erro ao processar {tipo}: {e}")
        registros_log.append({
            "origem": tipo,
            "arquivo": "N/A",
            "tamanho_kb": "0",
            "status": f"Erro: {str(e)}"
        })


def gerar_log_auditoria(registros_log: list):
    """Escreve o log de metadados e rastreabilidade."""
    caminho_log = os.path.join(STAGING_DIR, "metadados_carga.txt")
    agora = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    with open(caminho_log, "w", encoding="utf-8") as f:
        f.write("=" * 70 + "\n")
        f.write("LOG DE RASTREABILIDADE DA CARGA - DADOS TSE 2024 (PERNAMBUCO)\n")
        f.write(f"Data/Hora da Execução: {agora}\n")
        f.write(f"Destino: {STAGING_DIR}\n")
        f.write("=" * 70 + "\n\n")

        f.write(f"{'ORIGEM':<18} | {'ARQUIVO':<40} | {'TAMANHO':<12} | STATUS\n")
        f.write("-" * 90 + "\n")
        for reg in registros_log:
            f.write(f"{reg['origem']:<18} | {reg['arquivo']:<40} | {reg['tamanho_kb']:<12} | {reg['status']}\n")

    print(f"\n[v] Metadados salvos em: {caminho_log}")


def main():
    setup_ambiente()
    registros_log = []

    for tipo, url in URLS.items():
        download_e_extrair(tipo, url, registros_log)

    gerar_log_auditoria(registros_log)


if __name__ == "__main__":
    main()