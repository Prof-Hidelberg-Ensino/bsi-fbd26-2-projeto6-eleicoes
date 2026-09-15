# Projeto de Banco de Dados: Diga lá meu candidato! 
**Disciplina:** Fundamentos de Banco de Dados (2026.2)  
**Instituição:** UFRPE / UAST — Bacharelado em Sistemas de Informação  
**Professor:** Me. Hidelberg O. Albuquerque  

---

## Equipe (Grupo 06)
* Caio Fernando
* Ingryd Rayla
* Lucas Teixeira
* Pedro Murilo
* Vinicius Rafael

---

## 1. Visão Geral e Subtema Escolhido

* **Tema Geral:** Eleições Brasileiras (Dados Abertos do TSE)
* **Subtema Selecionado:** **Patrimônio, Financiamento e Sucesso Eleitoral**

### 1.1 Três Subtemas Analisados pela Equipe
1. **Representatividade Demográfica nas Eleições:** Focado em gênero, raça e ocupação nas candidaturas proporcionais. *(Descartado: risco elevado de recair em consultas puramente descritivas e triviais)*.
2. **Concentração de Fornecedores e Despesas:** Rastreamento exclusivo das empresas fornecedoras das campanhas. *(Descartado: dispersão excessiva dos dados fiscais e baixa ligação direta com o perfil individual do candidato)*.
3. **Patrimônio, Financiamento e Sucesso Eleitoral:** Cruzamento da declaração detalhada de patrimônio prévio, receitas de financiamento de campanha mobilizadas e o desfecho nas urnas. *(ESCOLHIDO)*.

### 1.2 Justificativa da Escolha
Os recursos financeiros representam o principal gargalo e a maior barreira de entrada na disputa eleitoral real. Em vez de focar apenas em dados demográficos descritivos, essa abordagem permite ao banco de dados investigar se o sucesso nas urnas decorre da riqueza individual do candidato ou do investimento partidário.

---

## 2. Perguntas Analíticas

O banco de dados relacional está sendo projetado para responder às seguintes questões de negócio:

1. Quem investe dinheiro próprio na campanha tem um custo por voto menor do que quem depende só do partido?
2. O perfil dos bens declarados muda significativamente de acordo com o cargo disputado (ex: Prefeito vs. Vereador)?
3. Os partidos repassam mais verba de campanha para quem já é rico ou para quem tem menos recursos?
4. Candidatos que tentam a reeleição declaram patrimônio significativamente superior aos novos candidatos para o mesmo cargo?

---

## 3. Identificação e Diagnóstico das Fontes de Dados (Staging)

* **Fonte Primária:** Repositório de Microdados Abertos do Tribunal Superior Eleitoral (TSE) e Sistema de Prestação de Contas Eleitorais (SPCE).
* **Recorte Inicial:** Eleições Municipais de 2024 — Pernambuco (PE).
* **Forma de Obtenção:** Ingestão automatizada via scripts em Python diretamente para a pasta `data/staging/`, preservando a integridade original dos arquivos.

### Diagnóstico de Qualidade dos Dados Brutos:
* **Perfil dos Candidatos (`consulta_cand_2024_PE.csv`):**
  * Registros: **16.073** | Colunas: **50**
  * Ocorrências de sentinelas textuais (como `NÃO INFORMADO` em cor/raça): **159**.
  * Ausência de federação partidária (`NR_FEDERACAO` com sentinela): **79,8%** (comportamento esperado de concorrência por legenda isolada).
  * Omissão do CPF (`NR_CPF_CANDIDATO` com sentinela): **100%** (mascaramento deliberado da fonte por conformidade com a LGPD).
* **Declaração de Bens (`bem_candidato_2024_PE.csv`):**
  * Registros: **17.309** | Colunas: **19**
  * Candidatos únicos cadastrados: **16.065** | Candidatos com bens declarados: **6.686** (41,61%).
  * Patrimônio total consolidado no estado: **R$ 1.650.224.994,92**.
  * Integridade da chave estrangeira (`SQ_CANDIDATO`): **100% de consistência referencial** (0 registros órfãos).
  * Peculiaridades de ETL: necessidade de conversão da formatação monetária (vírgula decimal para ponto flutuante) e adequação do encoding `ISO-8859-1`.
* **Prestação de Contas / Receitas dos Candidatos (`receitas_candidatos_2024_PE.csv`):**
  * Registros: **46.507** transações financeiras | Colunas: **60**
  * Detalhamento contábil: discrimina repasses do FEFC, Fundo Partidário, Doações de Pessoas Físicas e Recursos Próprios (`DS_ORIGEM_RECEITA`).
  * Integridade da chave estrangeira (`SQ_CANDIDATO`): viabiliza o vínculo transacional direto com o perfil do candidato e seus bens declarados.
  * Peculiaridades de ETL: sanitização de sentinelas em doadores (`#NULO`), tratamento de datas contábeis e conversão do valor nominal arrecadado (`VR_RECEITA`) para `DECIMAL(15,2)`.

Os dicionários completos de dados com tipos, exemplos práticos e mapeamento de sentinelas encontram-se em:
* `docs/dicionario_candidatos.md`
* `docs/dicionario_bens.md`
* `docs/dicionario_receitas.md`

---

## 4. Entidades Preliminares Mapeadas

A partir da análise dos arquivos da camada de staging, foram identificadas as seguintes entidades conceituais para o futuro modelo relacional normalizado:
* **CANDIDATO:** Identificador único (`SQ_CANDIDATO`), número de urna, nome completo, gênero, escolaridade e ocupação.
* **PARTIDO / COLIGACAO:** Identificador da agremiação, sigla partidária, número da legenda e federações associadas.
* **BEM_CANDIDATO:** Chave ordinal composta, descrição do bem, tipo patrimonial e valor monetário consolidado (relação $N:1$ com Candidato).
* **RECEITA_CAMPANHA:** Lançamento de arrecadação, espécie de pagamento (PIX, transferência), valor transacionado e origem do recurso (relação $N:1$ com Candidato).
* **MUNICIPIO / ZONA:** Código da unidade eleitoral (`SG_UE`) e circunscrição do pleito.
* **DESEMPENHO_ELEITORAL:** Situação de encerramento da apuração (`DS_SIT_TOT_TURNO`: eleito, suplente ou não eleito).

---

## 5. Relatório Resumido das Reuniões

* **Reunião 01:**  
  Leitura dos requisitos da Fase 01, discussão sobre o tema central e divisão inicial das frentes de trabalho.
* **Reunião 02:**  
  Avaliação comparativa dos 3 subtemas; debate sobre as distorções entre patrimônio declarado e financiamento de campanha; decisão final pelo subtema econômico.
* **Reunião 03:**  
  Execução dos scripts de ingestão e análise exploratória; consolidação dos diagnósticos de qualidade, documentação dos dicionários iniciais e fechamento dos slides de apresentação.

---

## 6. Divisão de Responsabilidades

| Membro | Responsabilidades Principais |
| :--- | :--- |
| **Pedro Murilo** | Configuração do ambiente, script de ingestão e pipeline da camada de Staging |
| **Vinicius Rafael** | Execução da análise exploratória, diagnóstico de qualidade e verificação referencial |
| **Ingryd Rayla** | Estruturação e documentação dos dicionários de dados iniciais em Markdown |
| **Caio Fernando** | Comparação dos subtemas, justificativa da escolha e formulação das perguntas analíticas |
| **Lucas Teixeira** | Elaboração e diagramação da apresentação de slides em PDF |

---

## 7. Uso de Ferramentas de IA
* **Ferramenta utilizada:** Google Gemini
* **Finalidade:** Apoio na estruturação lógica dos scripts em Python (`01_download_tse_pe.py` e `02_analise_exploratoria.py`).
* **Link público do chat:** https://share.gemini.google/bJw1Yfa5dF94
