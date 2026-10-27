# Dicionário da Entidade: Candidato

| Atributo            | Descrição                                                          | Tipo de Dado | Restrições                              | Observações |
|:--------------------|:-------------------------------------------------------------------|:-------------|:----------------------------------------|:------------|
| `SQ_CANDIDATO`      | Identificador sequencial único do candidato gerado pelo TSE.       | Inteiro      | Identificador único. Não pode ser nulo. | -           |
| `NM_CANDIDATO`      | Nome civil completo do candidato.                                  | Texto        | Não pode ser nulo.                      | -           |
| `NM_URNA_CANDIDATO` | Nome ou denominação que é apresentada no ecrã da urna eletrónica.  | Texto        | Não pode ser nulo.                      | -           |
| `NR_CANDIDATO`      | Número atribuído à candidatura para votação.                       | Inteiro      | Não pode ser nulo. Positivo             | -           |
| `DS_CARGO`          | Cargo eletivo disputado no pleito (Prefeito ou Vereador).          | Texto        | Não pode ser nulo.                      | -           |
| `DS_GENERO`         | Género declarado perante a Justiça Eleitoral.                      | Texto        | Não pode ser nulo.                      | -           |
| `DS_GRAU_INSTRUCAO` | Grau de instrução formal concluído pelo candidato.                 | Texto        | Não pode ser nulo.                      | -           |
| `DS_COR_RACA`       | Cor ou pertença étnico-racial autodeclarada.                       | Texto        | Não pode ser nulo.                      | -           |
| `DS_OCUPACAO`       | Ocupação ou profissão principal exercida pelo candidato.           | Texto        | Não pode ser nulo.                      | -           |
| `DS_SIT_TOT_TURNO ` | Resultado e situação final apurada (ELEITO, NÃO ELEITO, SUPLENTE). | Texto        | Não pode ser nulo.                      | -           |