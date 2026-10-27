# Dicionário da Entidade: Partido

| Atributo        | Descrição                                                               | Tipo de Dado     | Restrições                              | Observações |
|:----------------|:------------------------------------------------------------------------|:-----------------|:----------------------------------------|:------------|
| `NR_PARTIDO`    | Número oficial de identificação da agremiação partidária perante o TSE.  | Inteiro ( INT )  | Chave primária. Não pode ser nulo e deve ser único. | Identifica o partido no modelo do projeto. |
| `SG_PARTIDO`    | Sigla oficial do partido político.                                      | Texto ( VARCHAR )| Deve ser preenchido conforme a regra definida no modelo. | Deve corresponder à sigla oficial registrada no TSE. |
| `NM_PARTIDO`    | Nome por extenso da agremiação partidária.                              | Texto ( VARCHAR )| Não pode ser nulo.                      | - |
| `NM_FEDERACAO`  | Nome da federação partidária à qual o partido pertence, se houver.      | Texto ( VARCHAR )| Pode ser nulo.                          | Preenchido apenas se houver vínculo a federação. |
