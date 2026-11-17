# Projeto de Banco de Dados — Eleições Municipais 2024 (Pernambuco)

Este repositório contém a modelagem conceitual, o projeto lógico normalizado, os scripts de ETL em Python e a implementação em PostgreSQL de uma base de dados relacional construída a partir dos dados abertos do Tribunal Superior Eleitoral (TSE) referentes às Eleições Municipais de 2024 em Pernambuco.

**Disciplina:** Fundamentos de Banco de Dados (FBD 2026-2)  
**SGBD:** PostgreSQL  

---

## 1. Modelo Conceitual (DER)

![Modelo Conceitual](.Projeto_FBD2026-2/docs/modelo_conceitual_atualizado_grupo_6.png)

### Principais Alterações em Relação ao Modelo Original
* **Inclusão da entidade `ELEICAO`:** Adicionada para isolar os atributos referentes ao pleito (código da eleição, turno, tipo e data), evitando a repetição desses metadados em cada registo de candidato e preparando o modelo para múltiplos pleitos ou turnos.
* **Inclusão da entidade `DOADOR`:** Adicionada para desacoplar os dados cadastrais dos doadores de campanha (CPF/CNPJ e nome) dos registros financeiros, evitando duplicidade de informações nas transações de receita.
* **Inclusão da entidade `DESPESA`:** Adicionada para representar de forma independente os gastos de campanha declarados pelos candidatos (data, descrição, valor e tipo de registo), separando claramente o fluxo de saídas (`DESPESA`) do fluxo de entradas (`RECEITA`).
* **Ajuste de Cardinalidades:** Refinamento dos relacionamentos entre `CANDIDATO` e suas entidades associadas (`ELEICAO`, `BEM_CANDIDATO`, `DESPESA` e `RECEITA`), garantindo a obrigatoriedade e a integridade referencial das prestações de contas.
---

## 2. Modelo Lógico e Normalização

![Modelo Lógico Relacional](.Projeto_FBD2026-2/docs/modelo_logico_grupo_6.jpeg)

### Conformidade com a 3ª Forma Normal (3FN)
O esquema relacional foi projetado e validado respeitando rigorosamente os critérios da **3ª Forma Normal (3FN)**:
* **1FN:** Todos os atributos são atômicos e não existem grupos repetitivos ou colunas multivaloradas.
* **2FN:** Todas as tabelas possuem chaves primárias bem definidas e nenhum atributo não-chave depende apenas de parte de uma chave composta.
* **3FN:** Não existem dependências transitivas; atributos descritivos de partidos (`PARTIDO`), municípios (`MUNICIPIO`), pleitos (`ELEICAO`) e doadores (`DOADOR`) foram isolados em tabelas próprias, referenciadas exclusivamente por chaves estrangeiras (`FK`).

---

### 3. Dicionário de Dados

#### 1. `ELEICAO`
Armazena os metadados referentes aos pleitos e turnos eleitorais.

| Atributo | Tipo | Restrições | Descrição |
| :--- | :--- | :--- | :--- |
| `cd_eleicao` | `INT` | `PK` | Código identificador único da eleição no TSE. |
| `nr_turno` | `INT` | `NOT NULL` | Número do turno da eleição (1 ou 2). |
| `nm_tipo_eleicao` | `VARCHAR(100)` | - | Descrição do tipo de pleito (ex: Eleição Ordinária). |
| `dt_eleicao` | `DATE` | - | Data em que ocorreu a votação. |

---

#### 2. `PARTIDO`
Armazena os dados cadastrais dos partidos políticos e federações.

| Atributo | Tipo | Restrições | Descrição |
| :--- | :--- | :--- | :--- |
| `nr_partido` | `INT` | `PK` | Número identificador único do partido político. |
| `sg_partido` | `VARCHAR(20)` | `NOT NULL` | Sigla oficial do partido (ex: PSB, PL, PSDB). |
| `nm_partido` | `VARCHAR(150)` | `NOT NULL` | Nome completo da legenda partidária. |
| `nm_federacao` | `VARCHAR(150)` | - | Nome da federação partidária à qual pertence, se houver. |

---

#### 3. `MUNICIPIO`
Armazena as unidades eleitorais (municípios) onde ocorreram as disputas.

| Atributo | Tipo | Restrições | Descrição |
| :--- | :--- | :--- | :--- |
| `sg_ue` | `INT` | `PK` | Código identificador da Unidade Eleitoral (Município). |
| `nm_ue` | `VARCHAR(100)` | `NOT NULL` | Nome do município. |
| `sg_uf` | `CHAR(2)` | `NOT NULL` | Sigla da Unidade Federativa (PE). |

---

#### 4. `DOADOR`
Armazena os dados identificadores das pessoas físicas ou jurídicas que realizaram doações de campanha.

| Atributo | Tipo | Restrições | Descrição |
| :--- | :--- | :--- | :--- |
| `id_doador` | `SERIAL` | `PK` | Identificador único sequencial gerado internamente para o doador. |
| `nr_cpf_cnpj_doador` | `VARCHAR(20)` | - | CPF ou CNPJ do doador originário/direto. |
| `nm_doador` | `VARCHAR(200)` | `NOT NULL` | Nome completo ou razão social do doador. |

---

#### 5. `CANDIDATO`
Tabela central que armazena o perfil socioeconômico, político e o resultado eleitoral dos candidatos.

| Atributo | Tipo | Restrições | Descrição |
| :--- | :--- | :--- | :--- |
| `sq_candidato` | `BIGINT` | `PK` | Número sequencial único do candidato gerado pelo TSE. |
| `nr_candidato` | `INT` | `NOT NULL` | Número de urna do candidato. |
| `nm_candidato` | `VARCHAR(200)` | `NOT NULL` | Nome civil completo do candidato. |
| `nm_urna_candidato` | `VARCHAR(200)` | - | Nome escolhido para exibição na urna eletrónica. |
| `ds_cargo` | `VARCHAR(100)` | - | Cargo disputado (Prefeito, Vice-prefeito ou Vereador). |
| `ds_genero` | `VARCHAR(50)` | - | Gênero declarado pelo candidato. |
| `ds_cor_raca` | `VARCHAR(50)` | - | Cor ou raça autodeclarada. |
| `ds_grau_instrucao` | `VARCHAR(150)` | - | Nível de escolaridade declarado. |
| `ds_ocupacao` | `VARCHAR(150)` | - | Profissão ou ocupação principal declarada. |
| `ds_sit_tot_turno` | `VARCHAR(100)` | - | Situação de totalização no turno (Eleito, Suplente, Não Eleito, etc.). |
| `cd_eleicao` | `INT` | `FK`, `NOT NULL` | Referência à eleição (`ELEICAO.cd_eleicao`). |
| `nr_partido` | `INT` | `FK`, `NOT NULL` | Referência ao partido (`PARTIDO.nr_partido`). |
| `sg_ue` | `INT` | `FK`, `NOT NULL` | Referência ao município (`MUNICIPIO.sg_ue`). |

---

#### 6. `BEM_CANDIDATO`
Regista o património declarado pelos candidatos à Justiça Eleitoral.

| Atributo | Tipo | Restrições | Descrição |
| :--- | :--- | :--- | :--- |
| `sq_bem` | `SERIAL` | `PK` | Identificador único sequencial do bem declarado. |
| `ds_tipo_bem_candidato` | `VARCHAR(150)` | - | Categoria do património (ex: Imóvel, Veículo, Aplicação). |
| `ds_bem_candidato` | `TEXT` | - | Descrição detalhada do bem. |
| `vr_bem_candidato` | `NUMERIC(15,2)` | - | Valor monetário declarado do bem em Reais (R$). |
| `sq_candidato` | `BIGINT` | `FK`, `NOT NULL` | Referência ao candidato proprietário (`CANDIDATO.sq_candidato`). |

---

#### 7. `DESPESA`
Regista os gastos e pagamentos efetuados durante a campanha eleitoral.

| Atributo | Tipo | Restrições | Descrição |
| :--- | :--- | :--- | :--- |
| `sq_despesa` | `BIGINT` | `PK` | Identificador único sequencial do registo de despesa. |
| `data_despesa` | `DATE` | - | Data em que o pagamento da despesa foi efetuado. |
| `ds_despesa` | `TEXT` | - | Descrição da natureza ou objeto do gasto. |
| `valor_despesa` | `NUMERIC(15,2)` | - | Valor pago pela despesa em Reais (R$). |
| `tp_registro_despesa` | `VARCHAR(100)` | - | Classificação do registo financeiro (ex: Paga). |
| `sq_candidato` | `BIGINT` | `FK`, `NOT NULL` | Referência ao candidato responsável pelo gasto (`CANDIDATO.sq_candidato`). |

---

#### 8. `RECEITA`
Regista os recursos financeiros e doações arrecadados para a campanha.

| Atributo | Tipo | Restrições | Descrição |
| :--- | :--- | :--- | :--- |
| `sq_receita` | `SERIAL` | `PK` | Identificador único sequencial do registo de receita. |
| `dt_receita` | `DATE` | - | Data de entrada do recurso na conta de campanha. |
| `vr_receita` | `NUMERIC(15,2)` | - | Valor arrecadado em Reais (R$). |
| `ds_origem_receita` | `VARCHAR(150)` | - | Origem do recurso (ex: Recursos de Pessoas Físicas, Fundo Eleitoral). |
| `ds_fonte_receita` | `VARCHAR(150)` | - | Fonte financeira do recurso (ex: Outros Recursos, Fundo Partidário). |
| `ds_especie_receita` | `VARCHAR(150)` | - | Meio pelo qual o recurso foi transferido (ex: PIX, Transferência). |
| `sq_candidato` | `BIGINT` | `FK`, `NOT NULL` | Referência ao candidato beneficiário (`CANDIDATO.sq_candidato`). |
| `id_doador` | `INT` | `FK` | Referência ao doador do recurso (`DOADOR.id_doador`). |

---

## 4. Scripts DDL (Criação das Tabelas)

Abaixo encontra-se o script SQL utilizado para estruturar o esquema `public` no banco de dados `db_eleicoes_2024`:

```sql
CREATE TABLE eleicao (
    cd_eleicao INT PRIMARY KEY,
    nr_turno INT NOT NULL,
    nm_tipo_eleicao VARCHAR(100),
    dt_eleicao DATE
);

CREATE TABLE partido (
    nr_partido INT PRIMARY KEY,
    sg_partido VARCHAR(20) NOT NULL,
    nm_partido VARCHAR(150) NOT NULL,
    nm_federacao VARCHAR(150)
);

CREATE TABLE municipio (
    sg_ue INT PRIMARY KEY,
    nm_ue VARCHAR(100) NOT NULL,
    sg_uf CHAR(2) NOT NULL
);

CREATE TABLE doador (
    id_doador SERIAL PRIMARY KEY,
    nr_cpf_cnpj_doador VARCHAR(20),
    nm_doador VARCHAR(200) NOT NULL
);

CREATE TABLE candidato (
    sq_candidato BIGINT PRIMARY KEY,
    nr_candidato INT NOT NULL,
    nm_candidato VARCHAR(200) NOT NULL,
    nm_urna_candidato VARCHAR(200),
    ds_cargo VARCHAR(100),
    ds_genero VARCHAR(50),
    ds_cor_raca VARCHAR(50),
    ds_grau_instrucao VARCHAR(150),
    ds_ocupacao VARCHAR(150),
    ds_sit_tot_turno VARCHAR(100),
    cd_eleicao INT NOT NULL,
    nr_partido INT NOT NULL,
    sg_ue INT NOT NULL,
    CONSTRAINT fk_candidato_eleicao FOREIGN KEY (cd_eleicao) REFERENCES eleicao(cd_eleicao),
    CONSTRAINT fk_candidato_partido FOREIGN KEY (nr_partido) REFERENCES partido(nr_partido),
    CONSTRAINT fk_candidato_municipio FOREIGN KEY (sg_ue) REFERENCES municipio(sg_ue)
);

CREATE TABLE bem_candidato (
    sq_bem SERIAL PRIMARY KEY,
    ds_tipo_bem_candidato VARCHAR(150),
    ds_bem_candidato TEXT,
    vr_bem_candidato NUMERIC(15,2),
    sq_candidato BIGINT NOT NULL,
    CONSTRAINT fk_bem_candidato FOREIGN KEY (sq_candidato) REFERENCES candidato(sq_candidato)
);

CREATE TABLE despesa (
    sq_despesa BIGINT PRIMARY KEY,
    data_despesa DATE,
    ds_despesa TEXT,
    valor_despesa NUMERIC(15,2),
    tp_registro_despesa VARCHAR(100),
    sq_candidato BIGINT NOT NULL,
    CONSTRAINT fk_despesa_candidato FOREIGN KEY (sq_candidato) REFERENCES candidato(sq_candidato)
);

CREATE TABLE receita (
    sq_receita SERIAL PRIMARY KEY,
    dt_receita DATE,
    vr_receita NUMERIC(15,2),
    ds_origem_receita VARCHAR(150),
    ds_fonte_receita VARCHAR(150),
    ds_especie_receita VARCHAR(150),
    sq_candidato BIGINT NOT NULL,
    id_doador INT,
    CONSTRAINT fk_receita_candidato FOREIGN KEY (sq_candidato) REFERENCES candidato(sq_candidato),
    CONSTRAINT fk_receita_doador FOREIGN KEY (id_doador) REFERENCES doador(id_doador)
);
```

---

## 4. Pipeline ETL e Dump da Base de Dados

* **Extração, Tratamento e Carga (ETL):** Os dados brutos extraídos do portal do TSE passaram por limpeza, padronização de datas/valores monetários, deduplicação e tratamento de integridade referencial via scripts em Python (`pandas` e `numpy`), localizados no diretório `/scripts`.
* **Dump SQL:** O arquivo **`dump_eleicoes_2024_pe.sql`**, localizado na pasta **`sql`**, contém a estrutura completa e todos os registros carregados e validados no PostgreSQL.

### Como Restaurar o Banco
Para reproduzir o ambiente localmente:

```bash
psql -U user_eleicoes -d db_eleicoes_2024 -f dump_eleicoes_2024_pe.sql
```