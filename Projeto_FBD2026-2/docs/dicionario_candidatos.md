# Dicionário de Dados: Perfil dos Candidatos 2024 (PE)

- **Total de Registros Analisados:** 16,073
- **Total de Atributos (Colunas):** 50
- **Granularidade da Tabela:** Cada linha representa o registro formal de uma candidatura em uma eleição e cargo específicos.

| Coluna | Tipo SQL | % Nulos/Sentinelas | Descrição Semântica do Atributo | Exemplo de Dado |
| :--- | :---: | :---: | :--- | :--- |
| `DT_GERACAO` | `DATE` | 0.0% | Data de extração e consolidação do arquivo pelo TSE | `14/09/2026` |
| `HH_GERACAO` | `VARCHAR(8)` | 0.0% | Hora de extração do arquivo pelo tribunal | `02:15:44` |
| `ANO_ELEICAO` | `VARCHAR(4)` | 0.0% | Ano de referência do processo eleitoral | `2024` |
| `CD_TIPO_ELEICAO` | `BIGINT` | 0.0% | Código do tipo de pleito (ex: 2 = Eleição Ordinária) | `2` |
| `NM_TIPO_ELEICAO` | `VARCHAR(50)` | 0.0% | Nome descritivo do tipo de eleição | `ELEIÇÃO ORDINÁRIA` |
| `NR_TURNO` | `BIGINT` | 0.0% | Turno da disputa eleitoral | `1` |
| `CD_ELEICAO` | `BIGINT` | 0.0% | Código identificador da eleição no sistema informatizado | `619` |
| `DS_ELEICAO` | `VARCHAR(100)` | 0.0% | Descrição textual da eleição | `Eleições Municipais 2024` |
| `DT_ELEICAO` | `DATE` | 0.0% | Data oficial de realização do primeiro turno | `06/10/2024` |
| `TP_ABRANGENCIA` | `VARCHAR(20)` | 0.0% | Abrangência territorial do pleito (Municipal, Estadual ou Federal) | `MUNICIPAL` |
| `SG_UF` | `VARCHAR(2)` | 0.0% | Sigla da Unidade da Federação onde ocorre a disputa | `PE` |
| `SG_UE` | `VARCHAR(10)` | 0.0% | Código numérico da Unidade Eleitoral (Município TSE) | `25810` |
| `NM_UE` | `VARCHAR(100)` | 0.0% | Nome do município correspondente à Unidade Eleitoral | `SERTÂNIA` |
| `CD_CARGO` | `BIGINT` | 0.0% | Código numérico do cargo em disputa (11=Prefeito, 13=Vereador) | `13` |
| `DS_CARGO` | `VARCHAR(50)` | 0.0% | Descrição textual do cargo eletivo | `VEREADOR` |
| `SQ_CANDIDATO` | `BIGINT` | 0.0% | Identificador único e sequencial do candidato no TSE (PK) | `170002205604` |
| `NR_CANDIDATO` | `BIGINT` | 0.0% | Número de urna do candidato | `45444` |
| `NM_CANDIDATO` | `VARCHAR(150)`| 0.0% | Nome civil completo registrado em cartório eleitoral | `HUMBERTO FLÁVIO PEREIRA DA SILVA` |
| `NM_URNA_CANDIDATO` | `VARCHAR(100)`| 0.0% | Nome ou alcunha que aparece na tela da urna eletrônica | `FLAVINHO DA FARMÁCIA` |
| `NM_SOCIAL_CANDIDATO` | `VARCHAR(100)`| 0.0% | Nome social registrado, caso requerido | `#NULO` |
| `NR_CPF_CANDIDATO` | `BIGINT` | 100.0% | Cadastro de Pessoa Física (ocultado pelo TSE por LGPD) | `N/A` |
| `DS_EMAIL` | `VARCHAR(100)`| 0.0% | Endereço eletrônico informado pelo candidato | `NÃO DIVULGÁVEL` |
| `CD_SITUACAO_CANDIDATURA` | `BIGINT` | 100.0% | Código da situação do registro de candidatura | `N/A` |
| `DS_SITUACAO_CANDIDATURA` | `VARCHAR(50)` | 0.0% | Situação jurídica da candidatura perante a Justiça Eleitoral | `#NE` |
| `TP_AGREMIACAO` | `VARCHAR(50)` | 0.0% | Tipo de organização (Partido isolado, Coligação ou Federação) | `FEDERAÇÃO` |
| `NR_PARTIDO` | `BIGINT` | 0.0% | Número da legenda partidária | `45` |
| `SG_PARTIDO` | `VARCHAR(20)` | 0.0% | Sigla oficial da agremiação partidária | `PSDB` |
| `NM_PARTIDO` | `VARCHAR(150)`| 0.0% | Denominação formal do partido político | `PARTIDO DA SOCIAL DEMOCRACIA BRASIL` |
| `NR_FEDERACAO` | `BIGINT` | 79.8% | Número de identificação da Federação partidária (se houver) | `100` |
| `NM_FEDERACAO` | `VARCHAR(150)`| 0.0% | Nome oficial da Federação partidária | `Federação PSDB CIDADANIA` |
| `SG_FEDERACAO` | `VARCHAR(50)` | 0.0% | Sigla representativa da composição da Federação | `PSDB/CIDADANIA` |
| `DS_COMPOSICAO_FEDERACAO` | `VARCHAR(100)`| 0.0% | Composição dos partidos associados na Federação | `PSDB/CIDADANIA` |
| `SQ_COLIGACAO` | `BIGINT` | 0.0% | Sequencial numérico da coligação majoritária | `170001739380` |
| `NM_COLIGACAO` | `VARCHAR(150)`| 0.0% | Nome registrado para a coligação de partidos | `FEDERAÇÃO` |
| `DS_COMPOSICAO_COLIGACAO` | `VARCHAR(255)`| 0.0% | Relação dos partidos e siglas coligadas | `Federação PSDB CIDADANIA (PSDB / CI` |
| `SG_UF_NASCIMENTO` | `VARCHAR(2)` | 0.0% | Sigla do estado federativo de nascimento do postulante | `PE` |
| `DT_NASCIMENTO` | `DATE` | 0.0% | Data de nascimento do candidato | `07/10/1964` |
| `NR_TITULO_ELEITORAL_CANDIDATO` | `BIGINT` | 0.0% | Número de inscrição do título de eleitor | `018444450884` |
| `CD_GENERO` | `BIGINT` | 0.0% | Código numérico de representação de gênero (2=Masc, 4=Fem) | `2` |
| `DS_GENERO` | `VARCHAR(20)` | 0.0% | Descrição textual do gênero declarado | `MASCULINO` |
| `CD_GRAU_INSTRUCAO`| `BIGINT` | 0.0% | Código numérico do nível de escolaridade atingido | `8` |
| `DS_GRAU_INSTRUCAO`| `VARCHAR(50)` | 0.0% | Nível de escolaridade concluído pelo candidato | `SUPERIOR COMPLETO` |
| `CD_ESTADO_CIVIL` | `BIGINT` | 0.0% | Código representativo do estado civil | `3` |
| `DS_ESTADO_CIVIL` | `VARCHAR(30)` | 0.0% | Estado civil declarado à época do registro | `CASADO(A)` |
| `CD_COR_RACA` | `BIGINT` | 0.0% | Código do IBGE para cor ou raça autodeclarada | `02` |
| `DS_COR_RACA` | `VARCHAR(30)` | 1.0% | Descrição da cor/raça autodeclarada pelo candidato | `PRETA` |
| `CD_OCUPACAO` | `BIGINT` | 0.0% | Código numérico da Classificação Brasileira de Ocupações | `297` |
| `DS_OCUPACAO` | `VARCHAR(100)`| 0.0% | Ocupação principal declarada no momento do registro | `SERVIDOR PÚBLICO ESTADUAL` |
| `CD_SIT_TOT_TURNO` | `BIGINT` | 3.7% | Código do desfecho do candidato no pleito | `4` |
| `DS_SIT_TOT_TURNO` | `VARCHAR(50)` | 0.0% | Desfecho eleitoral (ELEITO, ELEITO POR MÉDIA, NÃO ELEITO) | `NÃO ELEITO` |