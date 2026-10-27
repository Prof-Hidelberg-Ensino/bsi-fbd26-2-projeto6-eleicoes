# Dicionário da entidade: Receita

| Atributo | Descrição | Tipo de Dado | Restrições | Observações |
|---|---|---|---|---|
| SQ_RECEITA | Sequencial de identificação do registro da receita declarada pelo prestador de contas, gerado internamente pelos sistemas eleitorais | Inteiro | Identificador (chave primária); não pode ser nulo; valor único | - |
| VR_RECEITA | Valor da receita declarada, informado pelo prestador de contas, em Reais (R$) | Decimal | Não pode ser nulo | - |
| DT_RECEITA | Data da receita declarada, informada pelo prestador de contas | Data | Não pode ser nula | - |
| DS_ORIGEM_RECEITA | Origem da receita declarada, conforme o código DRD (Descrição de Receitas e Despesas) informado pelo prestador de contas | Texto | Não pode ser nulo | - |
| DS_FONTE_RECEITA | Tipo de fonte de recursos da receita declarada | Texto | Não pode ser nulo. Valores possíveis: Fundo Partidário, Outros Recursos, Fundo Especial, Não informado | - |
| DS_ESPECIE_RECEITA | Espécie de recurso utilizada na receita declarada | Texto | Não pode ser nulo. Valores possíveis: Cheque, Transferência eletrônica, Outros títulos de crédito, Depósito em espécie, Em espécie, Boleto, Cartão de crédito, Débito em conta, Estimado | - |
| NM_DOADOR | Nome do doador da receita informada pelo candidato prestador de contas, conforme declarado à Justiça Eleitoral | Texto | Pode ser nulo | - |


