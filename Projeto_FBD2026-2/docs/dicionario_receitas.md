# Dicionário de Dados: Receitas e Financiamento Eleitoral 2024 (PE)
- **Total de Registros (Linhas):** 46.507
- **Total de Atributos (Colunas):** 60
- **Granularidade da Tabela:** Cada registro representa uma transação individual de arrecadação/receita de campanha efetuada por um candidato (doações próprias, repasses de fundos públicos, doações de pessoas físicas ou transferências de outros candidatos/partidos).

| Coluna | Tipo SQL | % Nulos/Sentinelas | Descrição Semântica do Atributo | Exemplo de Dado |
| :--- | :---: | :---: | :--- | :--- |
| `DT_GERACAO` | `DATE` | 0.0% | Data de exportação dos dados contábeis pelo TSE | `13/09/2026` |
| `HH_GERACAO` | `VARCHAR(8)` | 0.0% | Horário de extração do lote contábil | `23:00:23` |
| `AA_ELEICAO` | `VARCHAR(4)` | 0.0% | Ano da prestação de contas eleitorais | `2024` |
| `CD_TIPO_ELEICAO` | `BIGINT` | 0.0% | Código do tipo de pleito municipal | `2` |
| `NM_TIPO_ELEICAO` | `VARCHAR(50)` | 0.0% | Nome por extenso do tipo de eleição | `ORDINÁRIA` |
| `CD_ELEICAO` | `BIGINT` | 0.0% | Identificador da eleição no sistema da Justiça Eleitoral | `619` |
| `DS_ELEICAO` | `VARCHAR(100)`| 0.0% | Descrição textual da eleição correspondente | `Eleições Municipais 2024` |
| `DT_ELEICAO` | `DATE` | 0.0% | Data da realização do pleito | `06/10/2024` |
| `ST_TURNO` | `VARCHAR(2)` | 0.0% | Número indicativo do turno ao qual a receita se refere | `1` |
| `TP_PRESTACAO_CONTAS` | `VARCHAR(50)` | 0.0% | Tipo da remessa de contas (Parcial, Final ou Retificadora) | `FINAL` |
| `DT_PRESTACAO_CONTAS` | `DATE` | 0.0% | Data protocolada da entrega da prestação de contas | `30/10/2024` |
| `SQ_PRESTADOR_CONTAS` | `BIGINT` | 0.0% | Sequencial identificador da conta do candidato no SPCE | `5277519672` |
| `SG_UF` | `VARCHAR(2)` | 0.0% | Sigla da UF onde a campanha arrecadou | `PE` |
| `SG_UE` | `VARCHAR(10)` | 0.0% | Código numérico da cidade onde a campanha foi realizada | `24910` |
| `NM_UE` | `VARCHAR(100)`| 0.0% | Nome do município onde o candidato fez campanha | `OLINDA` |
| `NR_CNPJ_PRESTADOR_CONTA`| `BIGINT` | 0.0% | CNPJ transitório criado especificamente para a campanha eleitoral | `56564234000116` |
| `CD_CARGO` | `BIGINT` | 0.0% | Código do cargo disputado pelo prestador da conta | `13` |
| `DS_CARGO` | `VARCHAR(50)` | 0.0% | Descrição do cargo (Prefeito, Vice-Prefeito, Vereador) | `Vereador` |
| `SQ_CANDIDATO` | `BIGINT` | 0.0% | Sequencial do candidato que recebeu a doação/recurso (FK) | `170002164227` |
| `NR_CANDIDATO` | `BIGINT` | 0.0% | Número eleitoral do candidato na urna | `27180` |
| `NM_CANDIDATO` | `VARCHAR(150)`| 0.0% | Nome formal do candidato beneficiário | `GLEICE KELLY GAMA DA SILVA` |
| `NR_CPF_CANDIDATO` | `BIGINT` | 100.0% | CPF do titular da candidatura (ocultado pelo TSE) | `N/A` |
| `NR_CPF_VICE_CANDIDATO` | `BIGINT` | 100.0% | CPF do vice na chapa majoritária (ocultado pelo TSE) | `N/A` |
| `NR_PARTIDO` | `BIGINT` | 0.0% | Número da legenda da candidatura financiada | `27` |
| `SG_PARTIDO` | `VARCHAR(20)` | 0.0% | Sigla do partido político | `DC` |
| `NM_PARTIDO` | `VARCHAR(150)`| 0.0% | Nome oficial do partido da candidatura | `Democracia Cristã` |
| `CD_FONTE_RECEITA` | `BIGINT` | 8.2% | Código da fonte originária do recurso financeiro | `1` |
| `DS_FONTE_RECEITA` | `VARCHAR(100)`| 0.0% | Descrição da fonte (ex: Fundo Partidário, Outros Recursos) | `OUTROS RECURSOS` |
| `CD_ORIGEM_RECEITA` | `BIGINT` | 8.2% | Código detalhado do tipo de recurso contábil | `10010200` |
| `DS_ORIGEM_RECEITA` | `VARCHAR(100)`| 0.0% | Origem real: Pessoas Físicas, Recursos Próprios, Fundo Especial | `Recursos de pessoas físicas` |
| `CD_NATUREZA_RECEITA` | `BIGINT` | 0.0% | Código de distinção entre recurso financeiro ou estimável | `1` |
| `DS_NATUREZA_RECEITA` | `VARCHAR(50)` | 0.0% | Natureza da receita (FINANCEIRO ou ESTIMADO/DOAÇÃO EM SERVIÇO) | `FINANCEIRO` |
| `CD_ESPECIE_RECEITA` | `BIGINT` | 8.2% | Código do meio de pagamento recebido | `19` |
| `DS_ESPECIE_RECEITA` | `VARCHAR(50)` | 0.0% | Meio de pagamento utilizado (PIX, Transferência, Depósito em espécie) | `PIX` |
| `CD_CNAE_DOADOR` | `BIGINT` | 52.9% | Classificação Econômica da entidade doadora (se pessoa jurídica) | `94928` |
| `DS_CNAE_DOADOR` | `VARCHAR(100)`| 0.0% | Descrição da atividade econômica da entidade | `#NULO` |
| `NR_CPF_CNPJ_DOADOR` | `BIGINT` | 8.2% | Documento fiscal do doador (parcialmente preservado nas contas) | `04017117490` |
| `NM_DOADOR` | `VARCHAR(150)`| 0.0% | Nome informado da pessoa física ou órgão doador | `ARTUR S OUTTES WANDERLEY` |
| `NM_DOADOR_RFB` | `VARCHAR(150)`| 0.0% | Razão social ou nome oficial na base da Receita Federal | `ARTUR SILVESTRE OUTTES WANDERLEY` |
| `CD_ESFERA_PARTIDARIA_DOADOR` | `BIGINT`| 79.0% | Código da esfera partidária da direção doadora | `N` |
| `DS_ESFERA_PARTIDARIA_DOADOR` | `VARCHAR(50)`| 0.0% | Esfera partidária doadora (Nacional, Estadual ou Municipal) | `#NULO` |
| `SG_UF_DOADOR` | `VARCHAR(2)` | 40.0% | Sigla do estado federativo do domicílio fiscal do doador | `PE` |
| `CD_MUNICIPIO_DOADOR` | `BIGINT` | 56.9% | Código TSE do município onde reside o doador | `26077` |
| `NM_MUNICIPIO_DOADOR` | `VARCHAR(100)`| 0.0% | Nome do município do domicílio fiscal do doador | `#NULO` |
| `SQ_CANDIDATO_DOADOR` | `BIGINT` | 62.0% | Sequencial caso a doação tenha partido de outro candidato | `170001928176` |
| `NR_CANDIDATO_DOADOR` | `BIGINT` | 61.1% | Número de urna do candidato que repassou a doação | `11888` |
| `CD_CARGO_CANDIDATO_DOADOR` | `BIGINT`| 61.1% | Código do cargo do candidato que efetuou a doação | `13` |
| `DS_CARGO_CANDIDATO_DOADOR` | `VARCHAR(50)`| 0.0% | Descrição do cargo do doador | `#NULO` |
| `NR_PARTIDO_DOADOR` | `BIGINT` | 40.0% | Número do partido doador em caso de repasses partidários | `11` |
| `SG_PARTIDO_DOADOR` | `VARCHAR(20)` | 0.0% | Sigla da agremiação doadora | `#NULO` |
| `NM_PARTIDO_DOADOR` | `VARCHAR(150)`| 0.0% | Denominação por extenso do partido doador | `#NULO` |
| `NR_RECIBO_DOACAO` | `BIGINT` | 28.5% | Identificador numérico oficial do recibo eleitoral emitido | `271801324910PE000001E` |
| `NR_DOCUMENTO_DOACAO`| `BIGINT` | 50.2% | Número do comprovante bancário ou ordem de transação | `00004017117490` |
| `SQ_RECEITA` | `BIGINT` | 8.2% | Sequencial único do lançamento contábil no SPCE | `41286034` |
| `DT_RECEITA` | `DATE` | 8.2% | Data em que o recurso entrou na conta bancária da campanha | `29/08/2024` |
| `DS_RECEITA` | `VARCHAR(255)`| 0.0% | Descrição livre do objeto ou finalidade do recurso | `#NULO` |
| `VR_RECEITA` | `DECIMAL(15,2)`| 0.0% | Valor monetário nominal arrecadado nesta transação (R$) | `4500,00` |
| `DS_NATUREZA_RECURSO_ESTIMAVEL` | `VARCHAR(100)`| 0.0% | Classificação de bens ou serviços cedidos sem transferência de moeda | `#NULO` |
| `DS_GENERO` | `VARCHAR(20)` | 0.0% | Gênero declarado da candidatura beneficiária do recurso | `Feminino` |
| `DS_COR_RACA` | `VARCHAR(30)` | 0.0% | Cor/raça da candidatura receptora do recurso financeiro | `Branca` |