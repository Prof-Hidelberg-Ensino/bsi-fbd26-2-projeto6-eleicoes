# Dicionário da Entidade: Municipio

| Atributo | Descrição | Tipo de Dado | Restrições | Observações |
|:---|:---|:---|:---|:---|
| `SG_UE` | Código da unidade eleitoral, conforme definido no DER do projeto. | Texto (`VARCHAR`) | Chave primária. Não pode ser nulo e deve ser único. | Identifica a unidade eleitoral no modelo do projeto. |
| `NM_UE` | Nome da unidade eleitoral correspondente ao município. | Texto (`VARCHAR`) | Deve ser preenchido conforme a regra definida no modelo. | Deve corresponder ao nome registrado nos dados do TSE. |
| `SG_UF` | Sigla da unidade federativa à qual o município pertence. | Texto (`CHAR(2)`) | Deve representar uma sigla válida de unidade federativa. | No recorte do projeto, o estado é Pernambuco (`PE`). |
