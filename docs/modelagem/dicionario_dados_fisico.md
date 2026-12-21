# Dicionário de dados físico (PostgreSQL)

> [EXTRAÍDO 2026-12 reorganização] Cópia da seção 4 de docs/historico/README-original.md (linhas 87-170).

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
