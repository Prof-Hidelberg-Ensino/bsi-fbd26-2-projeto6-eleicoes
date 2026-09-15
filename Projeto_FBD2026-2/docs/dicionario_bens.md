# Dicionário de Dados: Declaração de Bens dos Candidatos 2024 (PE)

- **Total de Registros Analisados:** 17,309
- **Total de Atributos (Colunas):** 19
- **Granularidade da Tabela:** Cada registro representa um item patrimonial individual declarado por um candidato específico.

| Coluna | Tipo SQL | % Nulos/Sentinelas | Descrição Semântica do Atributo | Exemplo de Dado |
| :--- | :---: | :---: | :--- | :--- |
| `DT_GERACAO` | `DATE` | 0.0% | Data em que o TSE consolidou e exportou o lote de dados | `14/09/2026` |
| `HH_GERACAO` | `VARCHAR(8)` | 0.0% | Hora da exportação do lote pelo sistema do TSE | `02:16:49` |
| `ANO_ELEICAO` | `VARCHAR(4)` | 0.0% | Ano da eleição municipal de referência | `2024` |
| `CD_TIPO_ELEICAO` | `BIGINT` | 0.0% | Código numérico identificador do tipo de eleição | `2` |
| `NM_TIPO_ELEICAO` | `VARCHAR(50)` | 0.0% | Descrição do tipo de pleito | `Eleição Ordinária` |
| `CD_ELEICAO` | `BIGINT` | 0.0% | Identificador numérico da eleição | `619` |
| `DS_ELEICAO` | `VARCHAR(100)`| 0.0% | Descrição formal do processo eleitoral | `Eleições Municipais 2024` |
| `DT_ELEICAO` | `DATE` | 0.0% | Data do primeiro turno da eleição | `06/10/2024` |
| `SG_UF` | `VARCHAR(2)` | 0.0% | Unidade da Federação onde o candidato concorre | `PE` |
| `SG_UE` | `VARCHAR(10)` | 0.0% | Código da Unidade Eleitoral (município) perante o TSE | `25992` |
| `NM_UE` | `VARCHAR(100)`| 0.0% | Nome do município da circunscrição do candidato | `TAQUARITINGA DO NORTE` |
| `SQ_CANDIDATO` | `BIGINT` | 0.0% | Sequencial do candidato proprietário do bem (FK) | `170001950330` |
| `NR_ORDEM_BEM_CANDIDATO` | `BIGINT` | 0.0% | Número sequencial ordinal do bem na lista do candidato | `1` |
| `CD_TIPO_BEM_CANDIDATO` | `BIGINT` | 0.0% | Código padronizado pelo TSE para a categoria patrimonial | `12` |
| `DS_TIPO_BEM_CANDIDATO` | `VARCHAR(100)`| 0.0% | Descrição padronizada da categoria do bem (Casa, Terreno, Veículo) | `Casa` |
| `DS_BEM_CANDIDATO` | `VARCHAR(255)`| 0.0% | Detalhamento descritivo fornecido livremente pelo candidato | `CASA POPULAR` |
| `VR_BEM_CANDIDATO` | `DECIMAL(15,2)`| 0.0% | Valor declarado do bem em moeda corrente nacional (R$) | `150000,00` |
| `DT_ULT_ATUAL_BEM_CANDIDATO` | `DATE` | 0.0% | Data da última alteração ou inserção do item patrimonial | `07/07/2026` |
| `HH_ULT_ATUAL_BEM_CANDIDATO` | `VARCHAR(8)` | 0.0% | Hora da última modificação do registro no sistema | `15:06:54` |