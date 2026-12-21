# Dicionário de medidas e colunas

Gerado automaticamente a partir do modelo semântico em 21/12/2026 pelo script `docs/gerar_dicionario.py`. Não edite este arquivo à mão: altere a descrição no Power BI e rode o script de novo.

## Índice de medidas

| Pasta | Medida | Visibilidade |
|---|---|---|
| Medidas › 1 - Base | [Valor Boleto](#valor-boleto) | Oculta |
| Medidas › 1 - Base | [Valor Outros](#valor-outros) | Oculta |
| Medidas › 1 - Base | [Valor Pix](#valor-pix) | Oculta |
| Medidas › 1 - Base | [Valor TED](#valor-ted) | Oculta |
| Medidas › 2 - Volume | [Valor Pix (R$ tri)](#valor-pix-r-tri) | Visível |
| Medidas › 2 - Volume | [Valor TED (R$ tri)](#valor-ted-r-tri) | Visível |
| Medidas › 3 - Indicadores | [Participação Pix](#participação-pix) | Visível |
| Medidas › 3 - Indicadores | [Pix % da TED](#pix--da-ted) | Visível |
| Medidas › 3 - Indicadores | [Ticket Pix (R$)](#ticket-pix-r) | Visível |
| Medidas › 3 - Indicadores | [Ticket TED (R$)](#ticket-ted-r) | Visível |
| Medidas › 3 - Indicadores | [Var. Qtd TED desde nov/20](#var-qtd-ted-desde-nov20) | Visível |
| Medidas › 4 - Último mês | [Participação Pix (últ. mês)](#participação-pix-últ-mês) | Visível |
| Medidas › 4 - Último mês | [Pix % da TED (últ. mês)](#pix--da-ted-últ-mês) | Visível |
| Medidas › 4 - Último mês | [Ticket Pix (R$, últ. mês)](#ticket-pix-r-últ-mês) | Visível |
| Medidas › 9 - Auxiliares | [Última Data](#última-data) | Oculta |

## Medidas

### Valor Boleto

| Pasta | Formato | Visibilidade |
|---|---|---|
| Medidas › 1 - Base | `#,0` | Oculta |

**Descrição**

Soma do volume financeiro pago por boleto no período, em R$ milhões (unidade da fonte).

**Fórmula DAX**

```dax
SUM(fPagamentosMensal[valorBoleto])
```

**Explicação passo a passo**

| Elemento | O que faz |
|---|---|
| `SUM(valorBoleto)` | Soma o valor de boletos de todos os meses do contexto. |

### Valor Outros

| Pasta | Formato | Visibilidade |
|---|---|---|
| Medidas › 1 - Base | `#,0` | Oculta |

**Descrição**

Soma do volume financeiro de cheque, DOC e TEC no período, em R$ milhões. Agrupa os meios residuais para o gráfico de participação.

**Fórmula DAX**

```dax
SUM(fPagamentosMensal[valorCheque]) + SUM(fPagamentosMensal[valorDOC]) + SUM(fPagamentosMensal[valorTEC])
```

**Explicação passo a passo**

| Elemento | O que faz |
|---|---|
| `SUM(valorCheque) + SUM(valorDOC) + SUM(valorTEC)` | Soma os três meios de menor peso em uma única série. |

### Valor Pix

| Pasta | Formato | Visibilidade |
|---|---|---|
| Medidas › 1 - Base | `#,0` | Oculta |

**Descrição**

Soma do volume financeiro movimentado pelo Pix no período, em R$ milhões (unidade da fonte). Base das medidas de valor e do gráfico de participação.

**Fórmula DAX**

```dax
SUM(fPagamentosMensal[valorPix])
```

**Explicação passo a passo**

| Elemento | O que faz |
|---|---|
| `SUM(valorPix)` | Soma o valor do Pix de todos os meses do contexto (filtros e eixo do visual). |

### Valor TED

| Pasta | Formato | Visibilidade |
|---|---|---|
| Medidas › 1 - Base | `#,0` | Oculta |

**Descrição**

Soma do volume financeiro transferido por TED no período, em R$ milhões (unidade da fonte).

**Fórmula DAX**

```dax
SUM(fPagamentosMensal[valorTED])
```

**Explicação passo a passo**

| Elemento | O que faz |
|---|---|
| `SUM(valorTED)` | Soma o valor da TED de todos os meses do contexto. |

### Valor Pix (R$ tri)

| Pasta | Formato | Visibilidade |
|---|---|---|
| Medidas › 2 - Volume | `#,0.00` | Visível |

**Descrição**

Volume financeiro do Pix em R$ trilhões. Converte a unidade da fonte (R$ milhões) para leitura nos gráficos.

**Fórmula DAX**

```dax
DIVIDE(SUM(fPagamentosMensal[valorPix]), 1000000)
```

**Explicação passo a passo**

| Elemento | O que faz |
|---|---|
| `SUM(valorPix)` | Total do Pix no contexto, em R$ milhões. |
| `DIVIDE(..., 1000000)` | Divide por 1 milhão para converter de R$ milhões para R$ trilhões. |

### Valor TED (R$ tri)

| Pasta | Formato | Visibilidade |
|---|---|---|
| Medidas › 2 - Volume | `#,0.00` | Visível |

**Descrição**

Volume financeiro da TED em R$ trilhões. Converte a unidade da fonte (R$ milhões) para leitura nos gráficos.

**Fórmula DAX**

```dax
DIVIDE(SUM(fPagamentosMensal[valorTED]), 1000000)
```

**Explicação passo a passo**

| Elemento | O que faz |
|---|---|
| `SUM(valorTED)` | Total da TED no contexto, em R$ milhões. |
| `DIVIDE(..., 1000000)` | Divide por 1 milhão para converter de R$ milhões para R$ trilhões. |

### Participação Pix

| Pasta | Formato | Visibilidade |
|---|---|---|
| Medidas › 3 - Indicadores | `0.0%` | Visível |

**Descrição**

Fatia do Pix no valor total movimentado pelos meios da base (Pix, TED, boleto, cheque, DOC e TEC). Pix, TED, boleto e outros somam 100%.

**Fórmula DAX**

```dax
DIVIDE(
    SUM(fPagamentosMensal[valorPix]),
    SUM(fPagamentosMensal[valorPix]) + SUM(fPagamentosMensal[valorTED]) + SUM(fPagamentosMensal[valorBoleto])
        + SUM(fPagamentosMensal[valorCheque]) + SUM(fPagamentosMensal[valorDOC]) + SUM(fPagamentosMensal[valorTEC])
)
```

**Explicação passo a passo**

| Elemento | O que faz |
|---|---|
| `SUM(valorPix)` | Numerador: valor do Pix no contexto. |
| `Soma dos seis meios` | Denominador: valor total de todos os meios da base. |
| `DIVIDE` | Calcula a participação, com BLANK se o total for zero. |

### Pix % da TED

| Pasta | Formato | Visibilidade |
|---|---|---|
| Medidas › 3 - Indicadores | `0.0%` | Visível |

**Descrição**

Valor movimentado pelo Pix dividido pelo valor movimentado por TED no período. Acima de 100% significa que o Pix movimentou mais dinheiro que a TED.

**Fórmula DAX**

```dax
DIVIDE(SUM(fPagamentosMensal[valorPix]), SUM(fPagamentosMensal[valorTED]))
```

**Explicação passo a passo**

| Elemento | O que faz |
|---|---|
| `SUM(valorPix)` | Numerador: valor total do Pix no contexto. |
| `SUM(valorTED)` | Denominador: valor total da TED no mesmo contexto. |
| `DIVIDE` | Faz a divisão e retorna BLANK se a TED for zero, evitando erro. |

### Ticket Pix (R$)

| Pasta | Formato | Visibilidade |
|---|---|---|
| Medidas › 3 - Indicadores | `"R$" #,0` | Visível |

**Descrição**

Valor médio por transação Pix, em reais. A fonte traz valor em R$ milhões e quantidade em milhares, por isso o fator 1.000.

**Fórmula DAX**

```dax
DIVIDE(SUM(fPagamentosMensal[valorPix]) * 1000, SUM(fPagamentosMensal[quantidadePix]))
```

**Explicação passo a passo**

| Elemento | O que faz |
|---|---|
| `SUM(valorPix) * 1000` | Converte o valor de R$ milhões para R$ mil, na mesma escala da quantidade (milhares). |
| `SUM(quantidadePix)` | Quantidade de transações Pix, em milhares. |
| `DIVIDE` | Resultado em reais por transação; BLANK quando não há transações (antes de nov/2020). |

### Ticket TED (R$)

| Pasta | Formato | Visibilidade |
|---|---|---|
| Medidas › 3 - Indicadores | `"R$" #,0` | Visível |

**Descrição**

Valor médio por TED, em reais. A fonte traz valor em R$ milhões e quantidade em milhares, por isso o fator 1.000.

**Fórmula DAX**

```dax
DIVIDE(SUM(fPagamentosMensal[valorTED]) * 1000, SUM(fPagamentosMensal[quantidadeTED]))
```

**Explicação passo a passo**

| Elemento | O que faz |
|---|---|
| `SUM(valorTED) * 1000` | Converte o valor de R$ milhões para R$ mil, na mesma escala da quantidade (milhares). |
| `SUM(quantidadeTED)` | Quantidade de TEDs, em milhares. |
| `DIVIDE` | Resultado em reais por TED. |

### Var. Qtd TED desde nov/20

| Pasta | Formato | Visibilidade |
|---|---|---|
| Medidas › 3 - Indicadores | `0%;-0%;0%` | Visível |

**Descrição**

Variação da quantidade de TEDs do último mês do período em relação a nov/2020, mês de lançamento do Pix. Valor negativo indica queda.

**Fórmula DAX**

```dax
VAR ult = [Última Data]
VAR base = CALCULATE(SUM(fPagamentosMensal[quantidadeTED]), REMOVEFILTERS(fPagamentosMensal), fPagamentosMensal[Data] = DATE(2020, 11, 1))
VAR atual = CALCULATE(SUM(fPagamentosMensal[quantidadeTED]), fPagamentosMensal[Data] = ult)
RETURN DIVIDE(atual, base) - 1
```

**Explicação passo a passo**

| Elemento | O que faz |
|---|---|
| `VAR ult` | Guarda o último mês do período filtrado (medida Última Data). |
| `VAR base` | Quantidade de TEDs em nov/2020. REMOVEFILTERS ignora o filtro de ano, para a base ser sempre a mesma. |
| `VAR atual` | Quantidade de TEDs no último mês do período. |
| `RETURN DIVIDE(atual, base) - 1` | Variação percentual entre o último mês e nov/2020. |

### Participação Pix (últ. mês)

| Pasta | Formato | Visibilidade |
|---|---|---|
| Medidas › 4 - Último mês | `0%;-0%;0%` | Visível |

**Descrição**

Participação do Pix calculada só no último mês do período filtrado. Usado nos cartões de KPI.

**Fórmula DAX**

```dax
VAR ult = [Última Data]
RETURN CALCULATE([Participação Pix], fPagamentosMensal[Data] = ult)
```

**Explicação passo a passo**

| Elemento | O que faz |
|---|---|
| `VAR ult` | Guarda o último mês do período filtrado. |
| `CALCULATE(..., Data = ult)` | Recalcula a Participação Pix restringindo o contexto a esse mês. |

### Pix % da TED (últ. mês)

| Pasta | Formato | Visibilidade |
|---|---|---|
| Medidas › 4 - Último mês | `0.0%` | Visível |

**Descrição**

Pix % da TED calculado só no último mês do período filtrado. Usado nos cartões de KPI; sem filtro, mostra o mês mais recente da base.

**Fórmula DAX**

```dax
VAR ult = [Última Data]
RETURN CALCULATE([Pix % da TED], fPagamentosMensal[Data] = ult)
```

**Explicação passo a passo**

| Elemento | O que faz |
|---|---|
| `VAR ult` | Guarda o último mês do período filtrado. |
| `CALCULATE(..., Data = ult)` | Recalcula Pix % da TED restringindo o contexto a esse mês. |

### Ticket Pix (R$, últ. mês)

| Pasta | Formato | Visibilidade |
|---|---|---|
| Medidas › 4 - Último mês | `"R$" #,0` | Visível |

**Descrição**

Ticket médio do Pix no último mês do período filtrado, em reais. Usado nos cartões de KPI.

**Fórmula DAX**

```dax
VAR ult = [Última Data]
RETURN CALCULATE([Ticket Pix (R$)], fPagamentosMensal[Data] = ult)
```

**Explicação passo a passo**

| Elemento | O que faz |
|---|---|
| `VAR ult` | Guarda o último mês do período filtrado. |
| `CALCULATE(..., Data = ult)` | Recalcula o Ticket Pix restringindo o contexto a esse mês. |

### Última Data

| Pasta | Formato | Visibilidade |
|---|---|---|
| Medidas › 9 - Auxiliares | `General Date` | Oculta |

**Descrição**

Último mês disponível no contexto atual. Medida auxiliar usada pelas medidas de último mês; o resultado é guardado em variável porque o CALCULATE não aceita medida direto no filtro.

**Fórmula DAX**

```dax
MAX(fPagamentosMensal[Data])
```

**Explicação passo a passo**

| Elemento | O que faz |
|---|---|
| `MAX(Data)` | Retorna a maior data do contexto (o mês mais recente do filtro). |

## Colunas

| Tabela | Coluna | Tipo | Descrição |
|---|---|---|---|
| fPagamentosMensal | AnoMes | Da fonte | Ano e mês de referência no formato AAAAMM, como vem da API do Banco Central. |
| fPagamentosMensal | Data | Da fonte | Primeiro dia do mês de referência, criado a partir de AnoMes no Power Query. Eixo de tempo dos gráficos. |
| fPagamentosMensal | quantidadePix | Da fonte | Quantidade (em milhares) de transações Pix liquidadas no mês. |
| fPagamentosMensal | valorPix | Da fonte | Volume financeiro (R$ milhões) das transações Pix liquidadas no mês. |
| fPagamentosMensal | quantidadeTED | Da fonte | Quantidade (em milhares) de TEDs realizadas no mês. |
| fPagamentosMensal | valorTED | Da fonte | Montante financeiro (R$ milhões) transferido por TED no mês. |
| fPagamentosMensal | quantidadeTEC | Da fonte | Quantidade (em milhares) de TECs no mês. Meio descontinuado, zerado desde mar/2024. |
| fPagamentosMensal | valorTEC | Da fonte | Montante financeiro (R$ milhões) de TECs no mês. |
| fPagamentosMensal | quantidadeCheque | Da fonte | Quantidade (em milhares) de cheques compensados no mês. |
| fPagamentosMensal | valorCheque | Da fonte | Montante financeiro (R$ milhões) de cheques compensados no mês. |
| fPagamentosMensal | quantidadeBoleto | Da fonte | Quantidade (em milhares) de boletos pagos no mês. |
| fPagamentosMensal | valorBoleto | Da fonte | Montante financeiro (R$ milhões) pago por boleto no mês. |
| fPagamentosMensal | quantidadeDOC | Da fonte | Quantidade (em milhares) de DOCs no mês. Meio descontinuado, zerado desde mar/2024. |
| fPagamentosMensal | valorDOC | Da fonte | Montante financeiro (R$ milhões) de DOCs no mês. |
| fPagamentosMensal | Ano | Calculada (DAX) | Ano do mês de referência (coluna calculada). Usada no filtro de ano. |
