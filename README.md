<div align="center">

# Diga lá meu candidato!

**Patrimônio declarado, financiamento e desempenho nas eleições municipais de 2024.**

![Projeto](https://img.shields.io/badge/Projeto-Acadêmico-2563eb?style=flat-square)
![Semestre](https://img.shields.io/badge/Semestre-2026.2-64748b?style=flat-square)

**Fundamentos de Bancos de Dados — FBD · Equipe 06**  
Bacharelado em Sistemas de Informação — UFRPE/UAST  
Professor: [Prof. Hidelberg O. Albuquerque](https://github.com/Prof-Hidelberg-Ensino)

[Visão geral](#visão-geral) • [Resultados](#resultados) • [Materiais](#materiais) • [Documentação](#documentação-e-apresentações) • [Execução](#como-executar) • [Equipe](#equipe) • [Licenciamento](#licença-e-distribuição)
</div>

---

## Visão geral

Patrimônio declarado, financiamento e desempenho nas eleições municipais de 2024. Projeto acadêmico com dados públicos, voltado à organização relacional e à exploração de informações do domínio.

### Objetivos

- Relacionar bens declarados, receitas, despesas e desfecho eleitoral por meio de consultas descritivas.
- Documentar o modelo de dados e os procedimentos de tratamento.
- Disponibilizar os resultados e materiais acadêmicos para consulta, respeitando as condições de uso dos dados.

## Resultados

Indicadores documentados pela equipe no README anterior (não auditados independentemente).

<div align="center">
<table>
  <tr>
    <td align="center" width="200"><h3>🗃️</h3><h2>16.065</h2>Candidatos analisados</td>
    <td align="center" width="200"><h3>📋</h3><h2>8</h2>Tabelas relacionais</td>
    <td align="center" width="200"><h3>📊</h3><h2>9</h2>Views analíticas</td>
  </tr>
</table>
</div>

> [!NOTE]
> Este projeto foi desenvolvido para fins acadêmicos e possui caráter experimental.

## Materiais

### Fontes de dados

| Fonte / responsável | Cobertura | Acesso | Condições |
|---|---|---|---|
| Tribunal Superior Eleitoral / microdados eleitorais | Pernambuco, eleições municipais de 2024. | [Portal oficial](https://dadosabertos.tse.jus.br/) | NI |

> [!IMPORTANT]
> Os dados utilizados estão sujeitos às condições de uso e distribuição estabelecidas pelas fontes originais.

### Ferramentas

![PostgreSQL](https://img.shields.io/badge/PostgreSQL-4169E1?style=flat-square&logo=postgresql&logoColor=white)
![Python](https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white)
![Pandas](https://img.shields.io/badge/Pandas-150458?style=flat-square&logo=pandas&logoColor=white)
![NumPy](https://img.shields.io/badge/NumPy-013243?style=flat-square&logo=numpy&logoColor=white)
![SQL](https://img.shields.io/badge/SQL-336791?style=flat-square)
![Metabase](https://img.shields.io/badge/Metabase-509EE3?style=flat-square&logo=metabase&logoColor=white)

## Documentação e apresentações

| Material | Acesso |
|---|---|
| Modelagem (DER, modelo lógico, dicionários) | [Acessar](docs/modelagem/) |
| Gráficos das análises | [Acessar](docs/entregas/) |
| SQL e dicionário extraídos do README anterior | [SQL](docs/sql/) · [Dicionário físico](docs/modelagem/dicionario_dados_fisico.md) · [README original](docs/historico/README-original.md) |
| Documentação e imagens | [Acessar](docs/) |
| Slides etapa 1 | [PDF](docs/apresentacoes/Diga%20l%C3%A1%20meu%20candidato%21.pdf) |
| Slides etapa 2 | [PDF](docs/apresentacoes/Fase%2002%20Diga%20l%C3%A1%20meu%20candidato%21.pdf) |
| Slides finais | [PDF](docs/apresentacoes/Fase%20Final%20Diga%20l%C3%A1%20meu%20candidato.pdf) |
| Links de apresentação | [Markdown](docs/apresentacoes/link_drive_apresentacao.md) |

## Estrutura do repositório


```text
.
├── README.md
├── LICENSE.md
├── MUDANCAS_REORGANIZACAO.md
├── docs/
│   ├── apresentacoes/   # slides (PDF) e links de vídeo
│   ├── entregas/        # gráficos (.jpg) das análises
│   ├── modelagem/       # DER, modelo lógico, dicionários de dados
│   ├── sql/             # SQL extraído do README anterior (cópia)
│   └── historico/       # README-original.md
├── scripts/             # 01_download_tse_pe.py, 02_analise_exploratoria.py, etl_tse.py
├── sql/                 # 01_ddl_tabelas.sql, 02_views_analiticas.sql
└── data/
    ├── staging/         # CSVs brutos do TSE (PE) e leiame
    ├── processed/       # tabelas normalizadas (.csv)
    ├── views/           # exportação das views (.csv)
    └── dump/            # dump_eleicoes_2024_pe_atualizado.sql (contém dados pessoais, ver MUDANCAS)
```

## Como executar

```bash
git clone https://github.com/Prof-Hidelberg-Ensino/bsi-fbd26-2-projeto6-eleicoes.git
cd bsi-fbd26-2-projeto6-eleicoes
```


Pré-requisitos: PostgreSQL, Python, Pandas, NumPy e Metabase. Restaurar `data/dump/dump_eleicoes_2024_pe_atualizado.sql` (ex.: `psql -U postgres -d db_eleicoes_2024 -f data/dump/dump_eleicoes_2024_pe_atualizado.sql`; comando não testado) e consultar as views.

> [!TIP]
> Consulte os materiais técnicos para detalhes de carga e configuração. Não utilize credenciais reais em arquivos versionados.

## Limitações e desafios

Diferenças entre médias não comprovam correlação estatística. Associações descritivas não demonstram efeito causal do patrimônio no resultado eleitoral. Ausência de bens declarados não equivale à ausência de patrimônio.

## Equipe

<table>
  <tr>
    <td align="center" width="180"><a href="https://github.com/caioFeernando"><img src="https://github.com/caioFeernando.png?size=120" width="90" alt="Foto de Caio Fernando"></a><br><strong>Caio Fernando</strong><br><sub>Perguntas analíticas e receitas</sub><br><a href="https://github.com/caioFeernando">GitHub</a></td>
    <td align="center" width="180"><a href="https://github.com/ingrydrayla"><img src="https://github.com/ingrydrayla.png?size=120" width="90" alt="Foto de Ingryd Rayla"></a><br><strong>Ingryd Rayla</strong><br><sub>DER, documentação e vídeo</sub><br><a href="https://github.com/ingrydrayla">GitHub</a> · <a href="https://www.linkedin.com/in/ingryd-rayla-503619348/">LinkedIn</a></td>
    <td align="center" width="180"><a href="https://github.com/lucasfilho-uast"><img src="https://github.com/lucasfilho-uast.png?size=120" width="90" alt="Foto de Lucas Teixeira"></a><br><strong>Lucas Teixeira</strong><br><sub>Dicionário de bens e slides</sub><br><a href="https://github.com/lucasfilho-uast">GitHub</a></td>
  </tr>
  <tr>
    <td align="center" width="180"><a href="https://github.com/murilopd18"><img src="https://github.com/murilopd18.png?size=120" width="90" alt="Foto de Pedro Murilo"></a><br><strong>Pedro Murilo</strong><br><sub>ETL, SQL e painel</sub><br><a href="https://github.com/murilopd18">GitHub</a> · <a href="https://www.linkedin.com/in/pedro-feitosa-37193b454/">LinkedIn</a></td>
    <td align="center" width="180"><a href="https://github.com/ViniciusRafael-code"><img src="https://github.com/ViniciusRafael-code.png?size=120" width="90" alt="Foto de Vinicius Queiroz"></a><br><strong>Vinicius Queiroz</strong><br><sub>Qualidade de dados e documentação</sub><br><a href="https://github.com/ViniciusRafael-code">GitHub</a> · <a href="https://www.linkedin.com/in/vin%C3%ADcius-queiroz-581b05454/">LinkedIn</a></td>
  </tr>
</table>

## Licença e distribuição

[![Licença](https://img.shields.io/badge/Licença-CC_BY--NC_4.0-lightgrey?style=flat-square&logo=creativecommons)](https://creativecommons.org/licenses/by-nc/4.0/deed.pt-br)

Todos os itens deste repositório — código-fonte, scripts, dados tratados, resultados, documentação e demais artefatos — são licenciados sob **Creative Commons Atribuição-NãoComercial 4.0 Internacional (CC BY-NC 4.0)**, com atribuição de autoria. Texto completo em [LICENSE.md](LICENSE.md).

> [!IMPORTANT]
> Dados e materiais de terceiros permanecem sujeitos às condições de suas respectivas fontes.

## Como citar

Caio Fernando; Ingryd Rayla; Lucas Teixeira; Pedro Murilo; Vinicius Queiroz. **Diga lá meu candidato!**. Projeto acadêmico de Fundamentos de Bancos de Dados, sob orientação do Prof. Hidelberg O. Albuquerque. UFRPE/UAST, 2026.

---
<div align="center">
<sub>Projeto acadêmico desenvolvido no âmbito das atividades de ensino.</sub>
</div>
