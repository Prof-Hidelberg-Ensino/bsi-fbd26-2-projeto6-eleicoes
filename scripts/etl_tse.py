import pandas as pd
import os
# [ALTERADO 2026-12 reorganização: BASE_DIR abaixo é caminho absoluto Windows do autor (pasta data/); após a reorganização, data/ fica na raiz do repositório. Não alterado para não mudar o comportamento; ajustar localmente.]

BASE_DIR = r"C:\Users\Pedro\PycharmProjects\Projeto_FBD2026-2\data"
STAGING_DIR = os.path.join(BASE_DIR, "staging")
PROCESSED_DIR = os.path.join(BASE_DIR, "processed")

os.makedirs(PROCESSED_DIR, exist_ok=True)
print(f"Diretório de saída configurado em: {PROCESSED_DIR}")

def encontrar_arquivo_csv(pasta, padrao_nome):
    """Varre a pasta e retorna apenas o arquivo .csv que contenha o padrão no nome, ignorando LEIAME e PDFs."""
    arquivos = [f for f in os.listdir(pasta) if padrao_nome in f and f.endswith('.csv')]
    if not arquivos:
        raise FileNotFoundError(f"Nenhum arquivo CSV contendo '{padrao_nome}' foi encontrado em {pasta}.")
    return os.path.join(pasta, arquivos[0])

def limpar_moeda(valor):
    """Converte padrão brasileiro '1.500,00' para float do banco '1500.00'"""
    if pd.isna(valor):
        return 0.0
    valor = str(valor).replace('.', '').replace(',', '.')
    return pd.to_numeric(valor, errors='coerce')

def formatar_data(dt_str):
    """Converte data DD/MM/AAAA para formato SQL AAAA-MM-DD"""
    try:
        return pd.to_datetime(dt_str, format='%d/%m/%Y').strftime('%Y-%m-%d')
    except:
        return None

print("Filtrando e carregando apenas arquivos CSV da pasta staging...")

caminho_cand = encontrar_arquivo_csv(STAGING_DIR, 'consulta_cand_2024')
caminho_bens = encontrar_arquivo_csv(STAGING_DIR, 'bem_candidato_2024')
caminho_receitas = encontrar_arquivo_csv(STAGING_DIR, 'receitas_candidatos_2024')
caminho_despesas = encontrar_arquivo_csv(STAGING_DIR, 'despesas_pagas_candidatos_2024')

df_cand = pd.read_csv(caminho_cand, sep=';', encoding='latin1', low_memory=False)
df_bens = pd.read_csv(caminho_bens, sep=';', encoding='latin1', low_memory=False)
df_receitas = pd.read_csv(caminho_receitas, sep=';', encoding='latin1', low_memory=False)
df_despesas = pd.read_csv(caminho_despesas, sep=';', encoding='latin1', low_memory=False)

print("Processando Tabelas Independentes...")

cols_eleicao = ['CD_ELEICAO', 'NR_TURNO', 'NM_TIPO_ELEICAO', 'DT_ELEICAO']
df_eleicao = df_cand[cols_eleicao].drop_duplicates().copy()
df_eleicao['DT_ELEICAO'] = df_eleicao['DT_ELEICAO'].apply(formatar_data)
df_eleicao.to_csv(os.path.join(PROCESSED_DIR, 'tabela_eleicao.csv'), sep=';', index=False, encoding='utf-8')

cols_partido = ['NR_PARTIDO', 'SG_PARTIDO', 'NM_PARTIDO', 'NM_FEDERACAO']
df_partido = df_cand[cols_partido].drop_duplicates(subset=['NR_PARTIDO']).copy()
df_partido.to_csv(os.path.join(PROCESSED_DIR, 'tabela_partido.csv'), sep=';', index=False, encoding='utf-8')

cols_municipio = ['SG_UE', 'NM_UE', 'SG_UF']
df_municipio = df_cand[cols_municipio].drop_duplicates(subset=['SG_UE']).copy()
df_municipio.to_csv(os.path.join(PROCESSED_DIR, 'tabela_municipio.csv'), sep=';', index=False, encoding='utf-8')

cols_doador_raw = ['NM_DOADOR', 'NM_DOADOR_RFB', 'NR_CPF_CNPJ_DOADOR']
df_doador = df_receitas[cols_doador_raw].drop_duplicates(subset=['NR_CPF_CNPJ_DOADOR']).copy()
df_doador.dropna(subset=['NR_CPF_CNPJ_DOADOR'], inplace=True)
df_doador.insert(0, 'ID_DOADOR', range(1, len(df_doador) + 1))
df_doador.to_csv(os.path.join(PROCESSED_DIR, 'tabela_doador.csv'), sep=';', index=False, encoding='utf-8')

print("Processando Tabela Candidato...")
cols_candidato = [
    'SQ_CANDIDATO', 'NM_CANDIDATO', 'DS_CARGO', 'DS_GENERO', 'NM_URNA_CANDIDATO',
    'NR_CANDIDATO', 'DS_SIT_TOT_TURNO', 'DS_COR_RACA', 'DS_GRAU_INSTRUCAO',
    'DS_OCUPACAO', 'CD_ELEICAO', 'NR_PARTIDO', 'SG_UE'
]
df_candidato_final = df_cand[cols_candidato].drop_duplicates(subset=['SQ_CANDIDATO']).copy()
df_candidato_final.to_csv(os.path.join(PROCESSED_DIR, 'tabela_candidato.csv'), sep=';', index=False, encoding='utf-8')

print("Processando Tabelas Dependentes...")
cols_bens = [
    'NR_ORDEM_BEM_CANDIDATO', 'SQ_CANDIDATO', 'CD_TIPO_BEM_CANDIDATO',
    'DS_TIPO_BEM_CANDIDATO', 'DS_BEM_CANDIDATO', 'VR_BEM_CANDIDATO'
]
df_bens_final = df_bens[cols_bens].copy()
df_bens_final['VR_BEM_CANDIDATO'] = df_bens_final['VR_BEM_CANDIDATO'].apply(limpar_moeda)
df_bens_final.to_csv(os.path.join(PROCESSED_DIR, 'tabela_bem_candidato.csv'), sep=';', index=False, encoding='utf-8')

cols_despesas_raw = ['DT_PAGTO_DESPESA', 'DS_DESPESA', 'VR_PAGTO_DESPESA', 'SQ_PRESTADOR_CONTAS']
df_despesas_final = df_despesas[cols_despesas_raw].copy()

# Renomeando para ficar exatamente como criamos no PostgreSQL
df_despesas_final.rename(columns={
    'DT_PAGTO_DESPESA': 'DATA_DESPESA',
    'VR_PAGTO_DESPESA': 'VALOR_DESPESA',
    'SQ_PRESTADOR_CONTAS': 'SQ_CANDIDATO'
}, inplace=True)

df_despesas_final['VALOR_DESPESA'] = df_despesas_final['VALOR_DESPESA'].apply(limpar_moeda)
df_despesas_final['DATA_DESPESA'] = df_despesas_final['DATA_DESPESA'].apply(formatar_data)
df_despesas_final['TP_REGISTRO_DESPESA'] = 'PAGA'
df_despesas_final.insert(0, 'SQ_DESPESA', range(1, len(df_despesas_final) + 1))
df_despesas_final.to_csv(os.path.join(PROCESSED_DIR, 'tabela_despesa.csv'), sep=';', index=False, encoding='utf-8')

cols_receitas_raw = [
    'VR_RECEITA', 'DT_RECEITA', 'DS_ORIGEM_RECEITA', 'DS_FONTE_RECEITA',
    'DS_ESPECIE_RECEITA', 'SQ_CANDIDATO', 'NR_CPF_CNPJ_DOADOR'
]
df_receitas_final = df_receitas[cols_receitas_raw].copy()
df_receitas_final['VR_RECEITA'] = df_receitas_final['VR_RECEITA'].apply(limpar_moeda)
df_receitas_final['DT_RECEITA'] = df_receitas_final['DT_RECEITA'].apply(formatar_data)

df_receitas_final = df_receitas_final.merge(df_doador[['ID_DOADOR', 'NR_CPF_CNPJ_DOADOR']], on='NR_CPF_CNPJ_DOADOR', how='left')
df_receitas_final.drop(columns=['NR_CPF_CNPJ_DOADOR'], inplace=True)
df_receitas_final.insert(0, 'SQ_RECEITA', range(1, len(df_receitas_final) + 1))
df_receitas_final.to_csv(os.path.join(PROCESSED_DIR, 'tabela_receita.csv'), sep=';', index=False, encoding='utf-8')

print("Processo concluído! Os 8 arquivos .csv estão prontos na pasta 'processed'.")