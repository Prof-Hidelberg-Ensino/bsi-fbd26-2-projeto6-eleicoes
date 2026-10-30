# Projeto de Banco de Dados: Diga lá meu candidato! 
**Disciplina:** Fundamentos de Banco de Dados (2026.2)  
**Instituição:** UFRPE / UAST — Bacharelado em Sistemas de Informação  
**Professor:** Hidelberg O. Albuquerque  

---

## Equipe (Grupo 06)
* Caio Fernando
* Ingryd Rayla
* Lucas Teixeira
* Pedro Murilo
* Vinicius Rafael

---

## 1. Mudanças na Pesquisa entre Fases (Evolução Fase 01 → Fase 02)

Na **Fase 01**, o trabalho concentrou-se na exploração das bases de dados abertos do Tribunal Superior Eleitoral (TSE) para as Eleições Municipais de 2024 em Pernambuco. Os dados encontravam-se armazenados em arquivos CSV planos e desnormalizados na camada de *staging* (`consulta_cand`, `bem_candidato` e `prestacao_contas_receita`).

Na **Fase 02**, o foco foi para a modelagem semântica formal do domínio:
1. **Desacoplamento e Identificação de Entidades:** Os dados brutos foram fragmentados em 5 entidades conceituais independentes (`CANDIDATO`, `BEM_CANDIDATO`, `RECEITA`, `PARTIDO` e `MUNICIPIO`), isolando informações de circunscrição eleitoral e agremiações partidárias que vinham acopladas ao registro da pessoa.
2. **Definição Formal do DER:** Mapeamento de relacionamentos semânticos com cardinalidades mínimas e máximas estritas (`1:1`, `0:n`, `1:n`), além do reconhecimento de `BEM_CANDIDATO` como entidade fraca dependente de `CANDIDATO`.
3. **Elaboração dos Dicionários Conceituais:** Filtragem de mais de 120 colunas brutas para manter apenas os atributos estratégicos necessários para atender ao negócio, especificando tipo de dado conceitual, restrições de obrigatoriedade/unicidade e observações de domínio.
4. **Alinhamento às 4 Perguntas Analíticas:** Validação formal de que cada pergunta formulada na Fase 01 possui os caminhos relacionais e os atributos essenciais representados no modelo conceitual.

---

## 2. Divisão de Responsabilidades da Equipe

A distribuição dos artefatos da Fase 02 foi organizada de forma equilibrada entre os integrantes do grupo:

| Integrante | Responsabilidades e Entregáveis                                                                               |
| :--- |:--------------------------------------------------------------------------------------------------------------|
| **Pedro Murilo** | Modelagem do DER no brModelo, elaboração do Dicionário Conceitual de `CANDIDATO`.                             |
| **Ingryd Rayla** | Elaboração do Dicionário Conceitual de `MUNICIPIO` e edição do vídeo de apresentação da equipe.               |
| **Vinicius Rafael** | Elaboração do Dicionário Conceitual de `PARTIDO` e realização do `README_FASE02.md`.               |
| **Lucas Teixeira** | Elaboração do Dicionário Conceitual da entidade fraca `BEM_CANDIDATO` e confecção dos slides da apresentação. |
| **Caio Fernando** | Elaboração do Dicionário Conceitual da entidade `RECEITA`.                                                    |

---

## 3. Relatório Resumido de Reuniões e Atuação dos Membros

### Reunião de Planejamento e Alinhamento da Fase 02
* **Data / Formato:** Reunião síncrona virtual da equipe.
* **Participantes:** Caio Fernando, Ingryd Rayla, Lucas Teixeira, Pedro Murilo e Vinicius Rafael.
* **Pauta e Decisões:**
  1. *Análise do feedback da Fase 01 e leitura dos requisitos do Entregável 02:* Definição de que o escopo deveria focar no DER formal de 5 entidades e nos dicionários conceituais individuais.
  2. *Revisão do DER:* Análise da cardinalidade do relacionamento com `BEM_CANDIDATO` (identificada como entidade fraca com chave discriminadora parcial) e com `RECEITA` (cardinalidade `0,n` para acomodar candidatos sem lançamentos cadastrados).
  3. *Padronização do Modelo de Dicionário:* Adoção do modelo de 5 colunas apresentado pelo professor (`Atributo`, `Descrição`, `Tipo de Dado`, `Restrições`, `Observações`).
  4. *Divisão de Tarefas:* Atribuição das tarefas individuais de documentação e definição dos prazos internos para gravação e submissão dos arquivos ao repositório.

---