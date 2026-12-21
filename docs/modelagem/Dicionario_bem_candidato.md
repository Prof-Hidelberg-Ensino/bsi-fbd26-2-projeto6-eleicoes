# Dicionário da Entidade: Bem_Candidato

| Atributo | Descrição | Tipo de Dado | Restrições | Observações |
| --- | --- | --- | --- | --- |
| NR_ORDEM_BEM_CANDIDATO | Número de ordenação do bem patrimonial do candidato de acordo com a sequencia de bens declarados por ele | Inteiro (INT) | Chave primária, não pode ser nulo e deve ser único | - |
| CD_TIPO_BEM_CANDIDATO | Código do tipo patrimonial declarado pelo candidato | Inteiro (INT) | Não pode ser nulo | - |
| DS_TIPO_BEM_CANDIDATO | Tipo do bem patrimonial declarado pelo candidato | Texto (VARCHAR) | Não pode ser nulo e deve ser preenchido conforme os tipo de bens patrimoniais aceitos pelo site | - |
| DS_BEM_CANDIDATO | Descrição detalhada do bem patrimonial declarado | Texto (VARCHAR) | - | - |
| VR_BEM_CANDIDATO | Valor, em reais, do bem patrimonial declarado pelo candidato | Real (DOUBLE) | Não pode ser nulo | - |
