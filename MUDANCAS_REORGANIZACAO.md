# Mudanças da reorganização (2026-12) — Projeto 06 (Diga lá meu candidato!)

Nada foi excluído. Movimentações com `git mv` (histórico preservado). Sem commit/push.

## (a) Movimentações origem → destino

| Origem | Destino |
|---|---|
| README.md | docs/historico/README-original.md (cópia fiel) |
| (novo) | README.md (novo README, links/árvore ajustados) |
| Projeto_FBD2026-2/scripts/ (3 .py) | scripts/ |
| Projeto_FBD2026-2/SQL/01_ddl_tabelas.sql | sql/01_ddl_tabelas.sql |
| Projeto_FBD2026-2/SQL/02_views_analiticas.sql | sql/02_views_analiticas.sql |
| Projeto_FBD2026-2/SQL/dump_eleicoes_2024_pe_atualizado.sql | data/dump/dump_eleicoes_2024_pe_atualizado.sql |
| Projeto_FBD2026-2/data/staging/ | data/staging/ |
| Projeto_FBD2026-2/data/processed/ | data/processed/ |
| Projeto_FBD2026-2/data/views/ | data/views/ |
| Projeto_FBD2026-2/docs/*.pdf (3 slides) e link_drive_apresentacao.md | docs/apresentacoes/ |
| Projeto_FBD2026-2/docs/dicionario_*.md, Dicionario_bem_candidato.md, modelo_logico_grupo_6.jpeg, modelo_conceitual_atualizado_grupo_6.png | docs/modelagem/ |
| Projeto_FBD2026-2/docs/*.jpg (10 gráficos 01..10) | docs/entregas/ |

Arquivos novos (cópias extraídas do README antigo, original mantido): docs/sql/ddl_extraido_do_readme.sql, docs/sql/views_extraidas_do_readme.sql, docs/modelagem/dicionario_dados_fisico.md.

## (b) Edições de conteúdo

- scripts/02_analise_exploratoria.py: `DOCS_DIR` de `docs` para `docs/modelagem` (dicionários gerados vão para a nova pasta); comentário `[ALTERADO ...]`. BASE_DIR já resolvia a raiz quando o script está em `scripts/`, então `data/staging` continua válido.
- scripts/etl_tse.py: apenas comentário `[ALTERADO ...]` (BASE_DIR é caminho absoluto Windows `C:\Users\Pedro\...`; não alterado).
- README.md: links e árvore atualizados; comando de restauração aponta para `data/dump/dump_eleicoes_2024_pe_atualizado.sql` (o README antigo citava `sql/dump_eleicoes_2024_pe.sql`, nome inexistente); linhas extras na tabela de documentação.
- Validação: ast/compilação dos 3 .py OK (sem executar); links relativos do README conferidos.

## (c) Dúvidas para o professor/equipe

- Pastas vazias `Projeto_FBD2026-2/{docs,data,SQL}` restaram no disco (o harness bloqueou rmdir); não são versionadas pelo git. Pode apagar manualmente.
- Dump vs README antigo: nome do dump divergia; confirmar se há outro dump "oficial".
- etl_tse.py usa caminho Windows fixo; equipe deve parametrizar.
- Nomes completos, perfis, licença de código, condições da fonte, links de vídeo etapa 2: pendentes (marcadores mantidos). LICENSES/ não criado.
- Os 10 gráficos .jpg foram colocados em docs/entregas/ (classificação por critério próprio).
- Dump de 20 MB e staging/processed versionados em Git comum (sem LFS).

## (d) Alertas de segurança/privacidade (apenas sinalizados)

- data/dump/dump_eleicoes_2024_pe_atualizado.sql: tabela `doador` com nome e CPF/CNPJ de doadores (pessoas físicas); candidato, receitas e despesas vinculadas. Também contém `OWNER TO user_eleicoes` (nome de usuário de BD, sem senha vista).
- data/processed/tabela_doador.csv: nome, nome RFB e CPF/CNPJ de doadores (CPF sem máscara/completo).
- data/staging/consulta_cand_2024_PE.csv: NR_CPF_CANDIDATO, DS_EMAIL, DT_NASCIMENTO, NR_TITULO_ELEITORAL_CANDIDATO (dados pessoais).
- data/staging/receitas_candidatos_2024_PE.csv, despesas_contratadas_candidatos_2024_PE.csv, receitas_candidatos_doador_originario_2024_PE.csv: CPF/CNPJ de candidatos, vices, doadores e fornecedores.
- Dados são públicos do TSE, mas a divulgação em repositório aberto merece avaliação (LGPD): recomenda-se avaliar anonimização/remoção do histórico e uso de .gitignore para staging/dump.
- scripts/etl_tse.py expõe nome de usuário local do Windows no caminho (baixo risco).

## (f) Segunda rodada (decisões do professor, 2026-12)
- Diretórios vazios Projeto_FBD2026-2/{data,docs,SQL} (0 arquivos) removidos com rmdir (apenas pastas vazias; nenhum arquivo afetado).
- data/staging (172 MB, sem LFS, maior arquivo ~88 MB) mantido versionado, com alerta de dados pessoais (CPF/CNPJ, e-mail, título de eleitor) de fonte pública do TSE; avaliação LGPD/anonimização fica pendente.
- Dump oficial confirmado: data/dump/dump_eleicoes_2024_pe_atualizado.sql (o README antigo citava nome inexistente).

## (z) Licença (decisão do professor, 2026-12)
- Adotada a CC BY-NC 4.0 para TODOS os itens (código e demais artefatos), a partir de `modelo_LICENSE.md` adaptado (o modelo previa MIT para o código; substituída pela CC BY-NC 4.0).
- Novo `LICENSE.md` na raiz; seção "Licença e distribuição" do README reescrita; marcadores `[LICENÇA ESCOLHIDA PELA EQUIPE]` e `[PENDÊNCIA: adicionar pasta LICENSES]` resolvidos. Pasta `LICENSES/` não é necessária.

## (zz) Pendências do README resolvidas (decisão do professor, 2026-12)
- Equipe: nomes, GitHub, LinkedIn e fotos (avatar público do GitHub) preenchidos a partir de `equipes.md`; contribuições mantidas apenas onde já constavam no README anterior (demais omitidas). Seção "Como citar" atualizada com os nomes da equipe.
- Removidos: badge "Status" (A validar/Em desenvolvimento), linha "Outros slides / vídeo da etapa 2", comentários de revisão e marcadores `[PENDÊNCIA: ...]`. Condições da fonte e data de extração: `NI` (não informado).
- Os alunos não farão novas modificações; os demais itens "pendentes" deste arquivo (seções c/d/e) permanecem apenas como registro histórico.
