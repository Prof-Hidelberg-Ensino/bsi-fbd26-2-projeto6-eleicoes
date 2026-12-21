# Projeto de Banco de Dados: Diga lá meu candidato!
**Subtema:** Patrimônio, Financiamento e Sucesso Eleitoral — Eleições Municipais 2024 (Pernambuco)  
**Disciplina:** Fundamentos de Banco de Dados (2026.2)  
**Instituição:** UFRPE / UAST — Bacharelado em Sistemas de Informação  
**Professor:** Hidelberg O. Albuquerque  
**SGBD & Ferramentas:** PostgreSQL · Python (Pandas/NumPy) · Metabase  

---

## Equipe (Grupo 06)
* **Caio Fernando**
* **Ingryd Rayla**
* **Lucas Teixeira**
* **Pedro Murilo**
* **Vinicius Rafael**

---

## 1. Visão Geral, Subtema Escolhido e Perguntas Analíticas

### 1.1 Seleção do Subtema
A partir dos microdados abertos do Tribunal Superior Eleitoral (TSE) para as Eleições Municipais de 2024 em Pernambuco, a equipe avaliou três recortes analíticos:

1. **Representatividade Demográfica nas Eleições:** Focado em gênero, raça e ocupação nas candidaturas proporcionais. *(Descartado: risco de recair em consultas puramente descritivas).*
2. **Concentração de Fornecedores e Despesas:** Rastreamento exclusivo das empresas fornecedoras das campanhas. *(Descartado: elevada dispersão fiscal e menor conexão direta com o perfil patrimonial individual).*
3. **Patrimônio, Financiamento e Sucesso Eleitoral:** Cruzamento da declaração detalhada de bens prévios, receitas e despesas de campanha mobilizadas e o desfecho nas urnas. *(Escolhido).*

**Justificativa:** Os recursos financeiros representam a principal barreira de entrada e competitividade na disputa eleitoral. O cruzamento entre patrimônio declarado, origem das receitas e desempenho eleitoral permite investigar se o sucesso nas urnas está associado à riqueza prévia do candidato ou à concentração do investimento partidário.

### 1.2 Perguntas Analíticas Investigadas
O banco de dados relacional foi projetado e implementado para responder às perguntas formuladas pela equipe e às questões de validação do domínio:

1. O perfil dos bens declarados muda significativamente de acordo com o cargo disputado (Prefeito, Vice-Prefeito e Vereador)?
2. Os partidos repassam mais verba de campanha para quem já possui maior patrimônio ou para candidatos com menos recursos?
3. Candidatos que tentam a reeleição declaram patrimônio significativamente superior aos novos candidatos para o mesmo cargo?
4. Qual o patrimônio total por candidato e o patrimônio médio por cargo disputado?
5. Quantos e quais candidatos não declararam nenhum bem à Justiça Eleitoral?
6. Qual o total arrecadado por origem de receita e qual o percentual de recursos próprios investidos nas campanhas?
7. Qual o tipo de bem mais frequente em cada cargo?
8. Quais candidatos eleitos possuíam patrimônio acima da média do seu respectivo cargo?

*(Nota metodológica: A questão exploratória inicial sobre "custo por voto" foi adaptada na etapa relacional para a análise de eficiência financeira e dependência de recursos próprios vs. fundos partidários, mantendo o escopo estrito das tabelas normalizadas de candidatos, bens, receitas e despesas).*

---

## 2. Diagnóstico dos Dados Brutos (Staging) e Evolução do Projeto

### 2.1 Diagnóstico da Camada Staging (Fase 01)
Os arquivos originais foram obtidos do portal de Dados Abertos do TSE e do Sistema de Prestação de Contas Eleitorais (SPCE) para Pernambuco (`PE`):

* **Candidatos (`consulta_cand_2024_PE.csv`):** 16.073 registros brutos (16.065 candidatos únicos validados) e 50 colunas. Identificação de 159 sentinelas textuais (`NÃO INFORMADO`), 79,8% sem federação partidária (`NR_FEDERACAO` nulo/sentinela) e 100% de omissão de CPF na fonte pública por conformidade com a LGPD.
* **Declaração de Bens (`bem_candidato_2024_PE.csv`):** 17.309 registros patrimoniais e 19 colunas. Do total de 16.065 candidatos, **6.686 (41,61%)** declararam bens, somando **R$ 1.650.224.994,92** em patrimônio consolidado no estado, com 100% de integridade referencial em `SQ_CANDIDATO`.
* **Prestação de Contas / Receitas (`receitas_candidatos_2024_PE.csv`):** 46.507 lançamentos financeiros e 60 colunas, discriminando Fundo Especial de Financiamento de Campanha (FEFC), Fundo Partidário, Doações de Pessoas Físicas e Recursos Próprios.

### 2.2 Evolução da Modelagem (Fase 01 → Fase 02 → Fase 03)
* **Fase 01 (Exploração e Staging):** Ingestão dos CSVs planos, tratamento de encoding (`ISO-8859-1`), conversão monetária e diagnóstico de qualidade.
* **Fase 02 (Modelagem Conceitual Inicial):** Desacoplamento dos arquivos planos em 5 entidades conceituais iniciais (`CANDIDATO`, `BEM_CANDIDATO` como entidade fraca, `RECEITA`, `PARTIDO` e `MUNICIPIO`) e elaboração dos dicionários conceituais individuais em `docs/`.
* **Fase 03 / 2VA (Normalização 3FN e Implementação Física):** Refinamento do DER e expansão para **8 entidades normalizadas** com a inclusão de `ELEICAO`, `DOADOR` e `DESPESA`, carga no PostgreSQL (`db_eleicoes_2024`), criação de **9 Views analíticas** e construção do dashboard interativo no **Metabase**.

---

## 3. Modelagem Conceitual (DER) e Lógica (3FN)

### 3.1 Modelo Conceitual Atualizado (DER)

![Modelo Conceitual](Projeto_FBD2026-2/docs/modelo_conceitual_atualizado_grupo_6.png)

**Principais Refinamentos no Modelo:**
* **Inclusão de `ELEICAO`:** Isola código da eleição, turno, tipo de pleito e data de votação, eliminando redundância nos registros de candidatura.
* **Inclusão de `DOADOR`:** Desacopla os dados cadastrais (nome, nome na Receita Federal e CPF/CNPJ) dos doadores das transações financeiras de receita.
* **Inclusão de `DESPESA`:** Separa formalmente os gastos pagos durante a campanha (`DESPESA`) das entradas financeiras (`RECEITA`).
* **Entidade Fraca `BEM_CANDIDATO`:** Modelada com chave primária composta `(nr_ordem_bem_candidato, sq_candidato)`, garantindo dependência existencial direta em relação a `CANDIDATO`.

### 3.2 Modelo Lógico Relacional e Conformidade com a 3FN

![Modelo Lógico Relacional](Projeto_FBD2026-2/docs/modelo_logico_grupo_6.jpeg)

O esquema lógico atende integralmente às três primeiras formas normais:
* **1ª Forma Normal (1FN):** Todos os atributos são atômicos, sem grupos repetitivos ou colunas multivaloradas.
* **2ª Forma Normal (2FN):** Todas as tabelas possuem chaves primárias simples ou compostas bem definidas, sem dependências parciais de atributos não-chave.
* **3ª Forma Normal (3FN):** Eliminação de dependências transitivas por meio da separação de atributos descritivos em `PARTIDO`, `MUNICIPIO`, `ELEICAO` e `DOADOR`, vinculados por chaves estrangeiras (`FK`).

Os dicionários conceituais detalhados da Fase 02 encontram-se disponíveis em `docs/dicionario_candidato.md`, `docs/Dicionario_bem_candidato.md`, `docs/dicionario_receita.md`, `docs/dicionario_partido.md` e `docs/dicionario_municipio.md`.

---

## 4. Dicionário de Dados Físico (PostgreSQL)

### 4.1 `ELEICAO`
| Atributo | Tipo | Restrições | Descrição |
| :--- | :--- | :--- | :--- |
| `cd_eleicao` | `INT` | `PK` | Código identificador único da eleição no TSE. |
| `nr_turno` | `INT` | - | Número do turno da eleição (1 ou 2). |
| `nm_tipo_eleicao` | `VARCHAR(100)` | - | Descrição do tipo de pleito (ex: Eleição Ordinária). |
| `dt_eleicao` | `DATE` | - | Data em que ocorreu a votação. |

### 4.2 `PARTIDO`
| Atributo | Tipo | Restrições | Descrição |
| :--- | :--- | :--- | :--- |
| `nr_partido` | `INT` | `PK` | Número identificador único do partido político. |
| `sg_partido` | `VARCHAR(20)` | - | Sigla oficial do partido (ex: PSB, PL, PT). |
| `nm_partido` | `VARCHAR(150)` | - | Nome completo da agremiação partidária. |
| `nm_federacao` | `VARCHAR(150)` | - | Nome da federação partidária associada, quando aplicável. |

### 4.3 `MUNICIPIO`
| Atributo | Tipo | Restrições | Descrição |
| :--- | :--- | :--- | :--- |
| `sg_ue` | `INT` | `PK` | Código identificador da Unidade Eleitoral (Município). |
| `nm_ue` | `VARCHAR(150)` | - | Nome do município pernambucano. |
| `sg_uf` | `CHAR(2)` | - | Sigla da Unidade Federativa (`PE`). |

### 4.4 `DOADOR`
| Atributo | Tipo | Restrições | Descrição |
| :--- | :--- | :--- | :--- |
| `id_doador` | `INT` | `PK` | Identificador único do doador cadastrado. |
| `nm_doador` | `VARCHAR(200)` | - | Nome declarado do doador na prestação de contas. |
| `nm_doador_rfb` | `VARCHAR(200)` | - | Nome ou razão social validada na Receita Federal. |
| `nr_cpf_cnpj_doador` | `VARCHAR(20)` | - | CPF ou CNPJ do doador originário/direto. |

### 4.5 `CANDIDATO`
| Atributo | Tipo | Restrições | Descrição |
| :--- | :--- | :--- | :--- |
| `sq_candidato` | `BIGINT` | `PK` | Número sequencial único do candidato gerado pelo TSE. |
| `nm_candidato` | `VARCHAR(200)` | - | Nome civil completo do candidato. |
| `ds_cargo` | `VARCHAR(100)` | - | Cargo disputado (`PREFEITO`, `VICE-PREFEITO` ou `VEREADOR`). |
| `ds_genero` | `VARCHAR(50)` | - | Gênero declarado pelo candidato. |
| `nm_urna_candidato` | `VARCHAR(200)` | - | Nome escolhido para exibição na urna eletrônica. |
| `nr_candidato` | `INT` | - | Número de urna do candidato. |
| `ds_sit_tot_turno` | `VARCHAR(100)` | - | Resultado da totalização (`ELEITO`, `ELEITO POR QP`, `SUPLENTE`, `NÃO ELEITO`). |
| `ds_cor_raca` | `VARCHAR(50)` | - | Cor ou raça autodeclarada. |
| `ds_grau_instrucao` | `VARCHAR(150)` | - | Nível de escolaridade declarado. |
| `ds_ocupacao` | `VARCHAR(150)` | - | Profissão ou ocupação principal declarada. |
| `cd_eleicao` | `INT` | `FK` | Referência à eleição (`ELEICAO.cd_eleicao`). |
| `nr_partido` | `INT` | `FK` | Referência ao partido (`PARTIDO.nr_partido`). |
| `sg_ue` | `INT` | `FK` | Referência ao município (`MUNICIPIO.sg_ue`). |

### 4.6 `BEM_CANDIDATO`
| Atributo | Tipo | Restrições | Descrição |
| :--- | :--- | :--- | :--- |
| `nr_ordem_bem_candidato` | `INT` | `PK` | Número sequencial discriminador do bem dentro da declaração do candidato. |
| `sq_candidato` | `BIGINT` | `PK`, `FK` | Referência ao candidato proprietário (`CANDIDATO.sq_candidato`). |
| `cd_tipo_bem_candidato` | `INT` | - | Código numérico da categoria patrimonial no TSE. |
| `ds_tipo_bem_candidato` | `VARCHAR(200)` | - | Categoria do bem (ex: Terreno, Casa, Veículo automotor). |
| `ds_bem_candidato` | `TEXT` | - | Descrição detalhada do bem declarado. |
| `vr_bem_candidato` | `NUMERIC(15,2)` | - | Valor monetário declarado do bem em Reais (R$). |

### 4.7 `DESPESA`
| Atributo | Tipo | Restrições | Descrição |
| :--- | :--- | :--- | :--- |
| `sq_despesa` | `BIGINT` | `PK` | Identificador único do registro de despesa. |
| `data_despesa` | `DATE` | - | Data em que a despesa foi realizada/paga. |
| `ds_despesa` | `TEXT` | - | Descrição da natureza ou objeto do gasto. |
| `valor_despesa` | `NUMERIC(15,2)` | - | Valor da despesa em Reais (R$). |
| `tp_registro_despesa` | `VARCHAR(100)` | - | Classificação do registro financeiro. |
| `sq_candidato` | `BIGINT` | `FK` | Referência ao candidato responsável (`CANDIDATO.sq_candidato`). |

### 4.8 `RECEITA`
| Atributo | Tipo | Restrições | Descrição |
| :--- | :--- | :--- | :--- |
| `sq_receita` | `BIGINT` | `PK` | Identificador único do registro de receita. |
| `vr_receita` | `NUMERIC(15,2)` | - | Valor arrecadado em Reais (R$). |
| `dt_receita` | `DATE` | - | Data de ingresso do recurso na conta de campanha. |
| `ds_origem_receita` | `VARCHAR(150)` | - | Origem do recurso (ex: Recursos de partidos políticos, Recursos próprios). |
| `ds_fonte_receita` | `VARCHAR(150)` | - | Fonte financeira (ex: Fundo Especial, Fundo Partidário, Outros Recursos). |
| `ds_especie_receita` | `VARCHAR(150)` | - | Meio de transferência (ex: PIX, Transferência eletrônica). |
| `sq_candidato` | `BIGINT` | `FK` | Referência ao candidato beneficiário (`CANDIDATO.sq_candidato`). |
| `id_doador` | `INT` | `FK` | Referência ao doador do recurso (`DOADOR.id_doador`). |

---

## 5. Implementação Física (DDL), Pipeline ETL e Restauração

### 5.1 Organização dos Scripts
* **`scripts/`:** Scripts em Python (`pandas` e `numpy`) responsáveis pela extração, limpeza de sentinelas, normalização de chaves e carga nas 8 tabelas relacionais.
* **`sql/01_ddl_tabelas.sql`:** Script DDL de criação das tabelas, chaves primárias e restrições de integridade referencial.
* **`sql/02_views_analiticas.sql`:** Script SQL com as 9 `VIEW`s analíticas criadas sobre o esquema `public`.
* **`sql/dump_eleicoes_2024_pe.sql`:** Dump completo da base `db_eleicoes_2024` contendo estrutura, registros carregados e views.
* **`data/views/`:** Exportação em formato `.csv` dos resultados gerados pelas views analíticas, permitindo a consulta direta das tabelas resultantes pelo navegador no GitHub.

### 5.2 Script DDL (`sql/01_ddl_tabelas.sql`)

```sql
CREATE TABLE eleicao (
    cd_eleicao INT PRIMARY KEY,
    nr_turno INT,
    nm_tipo_eleicao VARCHAR(100),
    dt_eleicao DATE
);

CREATE TABLE partido (
    nr_partido INT PRIMARY KEY,
    sg_partido VARCHAR(20),
    nm_partido VARCHAR(150),
    nm_federacao VARCHAR(150)
);

CREATE TABLE municipio (
    sg_ue INT PRIMARY KEY,
    nm_ue VARCHAR(150),
    sg_uf CHAR(2)
);

CREATE TABLE doador (
    id_doador INT PRIMARY KEY,
    nm_doador VARCHAR(200),
    nm_doador_rfb VARCHAR(200),
    nr_cpf_cnpj_doador VARCHAR(20)
);

CREATE TABLE candidato (
    sq_candidato BIGINT PRIMARY KEY,
    nm_candidato VARCHAR(200),
    ds_cargo VARCHAR(100),
    ds_genero VARCHAR(50),
    nm_urna_candidato VARCHAR(200),
    nr_candidato INT,
    ds_sit_tot_turno VARCHAR(100),
    ds_cor_raca VARCHAR(50),
    ds_grau_instrucao VARCHAR(150),
    ds_ocupacao VARCHAR(150),
    cd_eleicao INT,
    nr_partido INT,
    sg_ue INT,
    CONSTRAINT fk_cand_eleicao FOREIGN KEY (cd_eleicao) REFERENCES eleicao(cd_eleicao),
    CONSTRAINT fk_cand_partido FOREIGN KEY (nr_partido) REFERENCES partido(nr_partido),
    CONSTRAINT fk_cand_municpio FOREIGN KEY (sg_ue) REFERENCES municipio(sg_ue)
);

CREATE TABLE bem_candidato (
    nr_ordem_bem_candidato INT,
    sq_candidato BIGINT,
    cd_tipo_bem_candidato INT,
    ds_tipo_bem_candidato VARCHAR(200),
    ds_bem_candidato TEXT,
    vr_bem_candidato NUMERIC(15,2),
    PRIMARY KEY (nr_ordem_bem_candidato, sq_candidato),
    CONSTRAINT fk_bem_candidato FOREIGN KEY (sq_candidato) REFERENCES candidato(sq_candidato)
);

CREATE TABLE despesa (
    sq_despesa BIGINT PRIMARY KEY,
    data_despesa DATE,
    ds_despesa TEXT,
    valor_despesa NUMERIC(15,2),
    tp_registro_despesa VARCHAR(100),
    sq_candidato BIGINT,
    CONSTRAINT fk_despesa_candidato FOREIGN KEY (sq_candidato) REFERENCES candidato(sq_candidato)
);

CREATE TABLE receita (
    sq_receita BIGINT PRIMARY KEY,
    vr_receita NUMERIC(15,2),
    dt_receita DATE,
    ds_origem_receita VARCHAR(150),
    ds_fonte_receita VARCHAR(150),
    ds_especie_receita VARCHAR(150),
    sq_candidato BIGINT,
    id_doador INT,
    CONSTRAINT fk_receita_candidato FOREIGN KEY (sq_candidato) REFERENCES candidato(sq_candidato),
    CONSTRAINT fk_receita_doador FOREIGN KEY (id_doador) REFERENCES doador(id_doador)
);
```

### 5.3 Como Restaurar o Banco Localmente
Para recriar o banco de dados `db_eleicoes_2024` com todas as tabelas, dados e views no PostgreSQL:

```bash
psql -U postgres -d db_eleicoes_2024 -f sql/dump_eleicoes_2024_pe.sql
```

---

## 6. Views Analíticas e Visualização de Dados (Metabase)

Para viabilizar o consumo analítico no **Metabase** e responder diretamente às perguntas do projeto, foram implementadas **9 Views SQL** (`sql/02_views_analiticas.sql`).

### 6.1 Patrimônio Médio por Cargo (`vw_patrimonio_medio_cargo`)
* **Resultado:** Candidatos a **Prefeito** apresentam patrimônio médio de **R$ 747.419,17** (mais de 10 vezes superior à média dos candidatos a **Vereador**, de **R$ 71.430,87**), enquanto **Vice-Prefeitos** registram média de **R$ 367.376,75**.

```sql
CREATE OR REPLACE VIEW vw_patrimonio_medio_cargo AS
WITH patrimonio_por_candidato AS (
    SELECT
        c.sq_candidato,
        c.ds_cargo,
        COALESCE(SUM(b.vr_bem_candidato), 0) AS total_bens
    FROM candidato c
    LEFT JOIN bem_candidato b ON c.sq_candidato = b.sq_candidato
    GROUP BY c.sq_candidato, c.ds_cargo
)
SELECT
    ds_cargo AS cargo,
    COUNT(sq_candidato) AS qtd_candidatos,
    ROUND(AVG(total_bens), 2) AS patrimonio_medio,
    MAX(total_bens) AS maior_patrimonio
FROM patrimonio_por_candidato
GROUP BY ds_cargo
ORDER BY patrimonio_medio DESC;
```

![Patrimônio Médio por Cargo](Projeto_FBD2026-2/docs/01_patrimonio_medio_cargo.jpg)

---

### 6.2 Reeleição vs. Novos Candidatos (`vw_patrimonio_reeleicao_vs_novos`)
* **Resultado:** Na disputa proporcional (**Vereador**), candidatos que tentam a reeleição declaram patrimônio médio de **R$ 142.340,56** — mais que o dobro da média dos novos candidatos (**R$ 64.611,01**). Já na disputa majoritária (**Prefeito**), novos candidatos possuem patrimônio médio superior (**R$ 780.175,85**) ao dos prefeitos em exercício (**R$ 496.607,48**).

```sql
CREATE OR REPLACE VIEW vw_patrimonio_reeleicao_vs_novos AS
WITH patrimonio_por_candidato AS (
    SELECT
        c.sq_candidato,
        c.ds_cargo,
        CASE
            WHEN (c.ds_cargo = 'PREFEITO' AND c.ds_ocupacao ILIKE '%PREFEITO%')
              OR (c.ds_cargo = 'VEREADOR' AND c.ds_ocupacao ILIKE '%VEREADOR%')
                THEN 'Tentando Reeleição'
            ELSE 'Novo Candidato / Outra Ocupação'
        END AS perfil_candidatura,
        COALESCE(SUM(b.vr_bem_candidato), 0) AS patrimonio_total
    FROM candidato c
    LEFT JOIN bem_candidato b ON c.sq_candidato = b.sq_candidato
    WHERE c.ds_cargo IN ('PREFEITO', 'VEREADOR')
    GROUP BY c.sq_candidato, c.ds_cargo, c.ds_ocupacao
)
SELECT
    ds_cargo AS cargo,
    perfil_candidatura,
    COUNT(sq_candidato) AS qtd_candidatos,
    ROUND(AVG(patrimonio_total), 2) AS patrimonio_medio,
    MAX(patrimonio_total) AS maior_patrimonio
FROM patrimonio_por_candidato
GROUP BY ds_cargo, perfil_candidatura
ORDER BY ds_cargo, patrimonio_medio DESC;
```

![Reeleição vs Novos Candidatos](Projeto_FBD2026-2/docs/02_reeleicao_vs_novos.jpg)

---

### 6.3 Total Arrecadado por Origem e Recursos Próprios (`vw_receita_por_origem`)
* **Resultado:** Do montante total de **R$ 262,0 milhões** contabilizados, **82,50%** provêm de **Recursos de Partidos Políticos** (fundos públicos eleitoral e partidário), **10,42%** de Pessoas Físicas e apenas **4,10%** correspondem a **Recursos Próprios** dos candidatos.

```sql
CREATE OR REPLACE VIEW vw_receita_por_origem AS
SELECT
    ds_origem_receita AS origem_receita,
    COUNT(sq_receita) AS qtd_doacoes,
    SUM(vr_receita) AS total_arrecadado,
    ROUND((SUM(vr_receita) * 100.0 / SUM(SUM(vr_receita)) OVER ()), 2) AS percentual_total
FROM receita
GROUP BY ds_origem_receita
ORDER BY total_arrecadado DESC;
```

![Receita por Origem](Projeto_FBD2026-2/docs/03_receita_por_origem.jpg)

---

### 6.4 Repasse Partidário por Faixa Patrimonial (`vw_repasse_partidario_por_patrimonio`)
* **Resultado:** Existe forte correlação positiva entre patrimônio prévio e financiamento partidário: enquanto candidatos sem bens declarados recebem em média **R$ 5.345,45** de verba partidária, candidatos com patrimônio acima de R$ 1 milhão recebem média de **R$ 200.021,49** (cerca de 37 vezes mais).

```sql
CREATE OR REPLACE VIEW vw_repasse_partidario_por_patrimonio AS
WITH patrimonio_candidato AS (
    SELECT
        c.sq_candidato,
        c.ds_cargo,
        COALESCE(SUM(b.vr_bem_candidato), 0) AS patrimonio_total
    FROM candidato c
    LEFT JOIN bem_candidato b ON c.sq_candidato = b.sq_candidato
    GROUP BY c.sq_candidato, c.ds_cargo
),
verba_partidaria_candidato AS (
    SELECT
        sq_candidato,
        SUM(vr_receita) AS total_verba_partido
    FROM receita
    WHERE ds_origem_receita ILIKE '%PARTIDO%'
       OR ds_fonte_receita ILIKE '%FUNDO%'
    GROUP BY sq_candidato
),
classificacao AS (
    SELECT
        p.sq_candidato,
        p.patrimonio_total,
        COALESCE(v.total_verba_partido, 0) AS verba_recebida,
        CASE
            WHEN p.patrimonio_total = 0 THEN '1. Sem bens declarados (R$ 0)'
            WHEN p.patrimonio_total <= 100000 THEN '2. Até R$ 100 mil'
            WHEN p.patrimonio_total <= 500000 THEN '3. De R$ 100 mil a R$ 500 mil'
            WHEN p.patrimonio_total <= 1000000 THEN '4. De R$ 500 mil a R$ 1 milhão'
            ELSE '5. Acima de R$ 1 milhão'
        END AS faixa_patrimonial
    FROM patrimonio_candidato p
    LEFT JOIN verba_partidaria_candidato v ON p.sq_candidato = v.sq_candidato
)
SELECT
    faixa_patrimonial,
    COUNT(sq_candidato) AS qtd_candidatos,
    ROUND(AVG(patrimonio_total), 2) AS patrimonio_medio_faixa,
    SUM(verba_recebida) AS total_verba_repassada,
    ROUND(AVG(verba_recebida), 2) AS media_verba_por_candidato
FROM classificacao
GROUP BY faixa_patrimonial
ORDER BY faixa_patrimonial;
```

![Repasse Partidário por Patrimônio](Projeto_FBD2026-2/docs/04_repasse_partidario_patrimonio.jpg)

---

### 6.5 Perfil dos Bens Declarados por Cargo (`vw_perfil_bens_por_cargo`)
* **Resultado:** O perfil patrimonial varia conforme o cargo: entre **Vereadores**, **Veículos automotores (27,93%)** e **Casas (26,22%)** representam mais da metade do valor declarado; entre **Prefeitos**, há maior diversificação com peso relevante de **Outros Bens e Direitos**, **Terrenos** e **Participações Societárias**; entre **Vice-Prefeitos**, destacam-se **Fundos e Aplicações Financeiras**.

```sql
CREATE OR REPLACE VIEW vw_perfil_bens_por_cargo AS
SELECT
    c.ds_cargo AS cargo,
    b.ds_tipo_bem_candidato AS categoria_bem,
    COUNT(*) AS qtd_bens,
    SUM(b.vr_bem_candidato) AS valor_total_categoria,
    ROUND(AVG(b.vr_bem_candidato), 2) AS valor_medio_bem,
    ROUND(
        (SUM(b.vr_bem_candidato) * 100.0) /
        SUM(SUM(b.vr_bem_candidato)) OVER (PARTITION BY c.ds_cargo),
        2
    ) AS percentual_no_cargo
FROM candidato c
JOIN bem_candidato b ON c.sq_candidato = b.sq_candidato
GROUP BY c.ds_cargo, b.ds_tipo_bem_candidato
ORDER BY c.ds_cargo, valor_total_categoria DESC;
```

![Perfil dos Bens por Cargo](Projeto_FBD2026-2/docs/05_perfil_bens_cargo.jpg)

---

### 6.6 Eleitos com Patrimônio Acima da Média do Cargo (`vw_eleitos_acima_media_patrimonio`)
* **Resultado:** Identifica todos os candidatos eleitos (por maioria, quociente partidário ou média) cujo patrimônio declarado supera a média estadual de sua respectiva disputa (838 Vereadores, 52 Prefeitos e 40 Vice-Prefeitos).

```sql
CREATE OR REPLACE VIEW vw_eleitos_acima_media_patrimonio AS
WITH patrimonio_candidato AS (
    SELECT
        c.sq_candidato,
        c.nm_urna_candidato,
        c.ds_cargo,
        c.ds_sit_tot_turno,
        p.sg_partido,
        m.nm_ue AS municipio,
        COALESCE(SUM(b.vr_bem_candidato), 0) AS patrimonio_total
    FROM candidato c
    JOIN partido p ON c.nr_partido = p.nr_partido
    JOIN municipio m ON c.sg_ue = m.sg_ue
    LEFT JOIN bem_candidato b ON c.sq_candidato = b.sq_candidato
    GROUP BY c.sq_candidato, c.nm_urna_candidato, c.ds_cargo, c.ds_sit_tot_turno, p.sg_partido, m.nm_ue
),
media_por_cargo AS (
    SELECT
        ds_cargo,
        ROUND(AVG(patrimonio_total), 2) AS media_cargo
    FROM patrimonio_candidato
    GROUP BY ds_cargo
)
SELECT
    pc.nm_urna_candidato,
    pc.ds_cargo,
    pc.sg_partido,
    pc.municipio,
    pc.ds_sit_tot_turno AS status_eleicao,
    pc.patrimonio_total,
    mc.media_cargo AS media_patrimonio_cargo
FROM patrimonio_candidato pc
JOIN media_por_cargo mc ON pc.ds_cargo = mc.ds_cargo
WHERE pc.ds_sit_tot_turno ILIKE 'ELEITO%'
  AND pc.patrimonio_total > mc.media_cargo
ORDER BY pc.ds_cargo, pc.patrimonio_total DESC;
```

![Eleitos com Patrimônio Acima da Média](Projeto_FBD2026-2/docs/06_eleitos_acima_media.jpg)

---

### 6.7 Tipo de Bem Mais Frequente por Cargo (`vw_tipo_bem_mais_frequente_cargo`)
* **Resultado:** Em número de registros declarados, **Veículo automotor terrestre** lidera entre **Vereadores** (5.349 ocorrências) e **Vice-Prefeitos** (346 ocorrências), enquanto **Terreno** é o item mais recorrente nas declarações de **Prefeitos** (555 ocorrências).

```sql
CREATE OR REPLACE VIEW vw_tipo_bem_mais_frequente_cargo AS
WITH ranking_bens AS (
    SELECT
        c.ds_cargo AS cargo,
        b.ds_tipo_bem_candidato AS tipo_bem,
        COUNT(*) AS quantidade,
        SUM(b.vr_bem_candidato) AS valor_total_categoria,
        RANK() OVER (PARTITION BY c.ds_cargo ORDER BY COUNT(*) DESC) AS posicao
    FROM bem_candidato b
    JOIN candidato c ON b.sq_candidato = c.sq_candidato
    GROUP BY c.ds_cargo, b.ds_tipo_bem_candidato
)
SELECT
    cargo,
    tipo_bem AS bem_mais_frequente,
    quantidade,
    valor_total_categoria
FROM ranking_bens
WHERE posicao = 1
ORDER BY quantidade DESC;
```

![Tipo de Bem Mais Frequente por Cargo](Projeto_FBD2026-2/docs/07_tipo_bem_frequente.jpg)

---

### 6.8 Ranking de Patrimônio Total por Candidato (`vw_patrimonio_total_candidato`)
* **Resultado:** Consolida o patrimônio individual dos 16.065 candidatos, evidenciando a forte concentração no topo da pirâmide (liderada por Nen Cavalcanti com R$ 80,0 milhões e Pedrinho Barbosa com R$ 45,0 milhões, ambos em Vertentes, seguidos por Zé Almeida com R$ 34,25 milhões em São Bento do Una).

```sql
CREATE OR REPLACE VIEW vw_patrimonio_total_candidato AS
SELECT
    c.sq_candidato,
    c.nm_urna_candidato,
    c.ds_cargo,
    m.nm_ue AS municipio,
    COALESCE(SUM(b.vr_bem_candidato), 0) AS patrimonio_total
FROM candidato c
JOIN municipio m ON c.sg_ue = m.sg_ue
LEFT JOIN bem_candidato b ON c.sq_candidato = b.sq_candidato
GROUP BY c.sq_candidato, c.nm_urna_candidato, c.ds_cargo, m.nm_ue
ORDER BY patrimonio_total DESC;
```

![Top 10 Maiores Patrimônios](Projeto_FBD2026-2/docs/08_top10_maiores_bens.jpg)

---

### 6.9 Candidatos sem Bens Declarados e Taxa de Sucesso Eleitoral (`vw_candidatos_sem_bens`)
* **Resultado:** Exatamente **9.379 candidatos** (**58,38%** do universo analisado em Pernambuco) não declararam bens, e apenas **9,51%** deles foram eleitos comparação geral, candidatos **com bens declarados** alcançam uma taxa de eleição superior a **24%** — mais que o dobro do índice registrado por quem não possui patrimônio declarado.

```sql
CREATE OR REPLACE VIEW vw_candidatos_sem_bens AS
SELECT
    c.sq_candidato,
    c.nm_urna_candidato,
    c.ds_cargo,
    p.sg_partido,
    m.nm_ue AS municipio,
    c.ds_sit_tot_turno AS status_eleicao
FROM candidato c
JOIN partido p ON c.nr_partido = p.nr_partido
JOIN municipio m ON c.sg_ue = m.sg_ue
WHERE NOT EXISTS (
    SELECT 1
    FROM bem_candidato b
    WHERE b.sq_candidato = c.sq_candidato
)
ORDER BY m.nm_ue, c.nm_urna_candidato;

WITH status_patrimonial AS (
    SELECT
        c.sq_candidato,
        c.ds_sit_tot_turno,
        CASE
            WHEN EXISTS (
                SELECT 1
                FROM bem_candidato b
                WHERE b.sq_candidato = c.sq_candidato
            ) THEN 'Com Bens Declarados'
            ELSE 'Sem Bens Declarados'
        END AS perfil_patrimonial
    FROM candidato c
)
SELECT
    perfil_patrimonial,
    COUNT(*) AS total_candidatos,
    COUNT(*) FILTER (WHERE ds_sit_tot_turno ILIKE 'ELEITO%') AS qtd_eleitos,
    ROUND((COUNT(*) FILTER (WHERE ds_sit_tot_turno ILIKE 'ELEITO%') * 100.0) / COUNT(*), 2) AS pct_eleitos,
    COUNT(*) FILTER (WHERE ds_sit_tot_turno NOT ILIKE 'ELEITO%' OR ds_sit_tot_turno IS NULL) AS qtd_nao_eleitos,
    ROUND((COUNT(*) FILTER (WHERE ds_sit_tot_turno NOT ILIKE 'ELEITO%' OR ds_sit_tot_turno IS NULL) * 100.0) / COUNT(*), 2) AS pct_nao_eleitos
FROM status_patrimonial
GROUP BY perfil_patrimonial
ORDER BY pct_eleitos DESC;
```

![Candidatos sem Bens Declarados](Projeto_FBD2026-2/docs/09_candidatos_sem_bens.jpg)

![Comparação de Eleitos Com e Sem Bens](Projeto_FBD2026-2/docs/10_comparacao_eleitos_patrimonio.jpg)

---

## 7. Governança da Equipe e Documentação 

### 7.1 Divisão Consolidada de Responsabilidades
| Integrante | Contribuições ao Longo das Fases 01, 02 e 03                                                                                                      |
| :--- |:--------------------------------------------------------------------------------------------------------------------------------------------------|
| **Pedro Murilo** | Pipeline de ingestão/ETL em Python, implementação DDL/Views no PostgreSQL e dashboard no Metabase.                                                |
| **Vinicius Rafael** | Análise exploratória inicial, diagnóstico de qualidade referencial, Dicionário de `PARTIDO` e documentação das fases.                             |
| **Ingryd Rayla** | Dicionários iniciais e de `MUNICIPIO`, modelagem do DER no brModelo, organização documental e edição do vídeo de apresentação da equipe.          |
| **Caio Fernando** | Comparação de subtemas, formulação das perguntas analíticas e Dicionário Conceitual de `RECEITA`.                                                 |
| **Lucas Teixeira** | Dicionário Conceitual de `BEM_CANDIDATO` e diagramação das apresentações de slides (`docs/`).                                                     |

### 7.2 Artefatos de Apresentação e Reuniões
* **Apresentações em PDF e Links:** Disponíveis em `docs/Diga lá meu candidato!.pdf`, `docs/Fase 02 Diga lá meu candidato!.pdf`, `docs/Fase Final Diga lá meu candidato.pdf` e `docs/link_drive_apresentacao.md`.
* **Histórico de Reuniões:** A equipe realizou encontros síncronos em todas as etapas para definição do recorte econômico (Fase 01), revisão de cardinalidades e entidades fracas (Fase 02) e validação do modelo lógico 3FN, scripts SQL e gráficos do Metabase (Fase Final).
