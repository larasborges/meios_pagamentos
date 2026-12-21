# Pix x TED: o Pix está a um passo de passar a TED

Análise dos meios de pagamento no Brasil com dados abertos do Banco Central (jan/2020 a nov/2026), construída em Power BI com o modelo de dados separado do dashboard e versionada no Git.

![Dashboard Pix x TED](docs/dashboard.png)

## Principais descobertas

- **Em novembro de 2026, o Pix movimentou 99,7% do valor da TED.** Em novembro de 2021, eram 20%.
- **A TED não morreu, mudou de papel.** A quantidade de TEDs caiu 65% desde o lançamento do Pix (nov/2020), mas o valor movimentado segue acima de R$ 40 trilhões por ano desde 2022. O ticket médio da TED foi de cerca de R$ 13 mil para R$ 58 mil: ela virou o caminho das transferências grandes.
- **O Pix está subindo de patamar.** O ticket médio do Pix caiu de R$ 888 no lançamento para R$ 404 em meados de 2024, com a popularização em pagamentos pequenos, e voltou a subir: R$ 481 em nov/2026.
- **O boleto perde espaço.** A participação dele no valor movimentado caiu de 12,3% para 6,7%.

## Perguntas de negócio

1. O Pix já é o principal meio de transferência do país, em quantidade e em valor?
2. O Pix está substituindo a TED ou criando volume novo?
3. O Pix está passando a ser usado para pagamentos maiores?
4. Como evolui a participação de cada meio no valor movimentado?

## Fonte dos dados

| Item | Detalhe |
|---|---|
| Origem | Banco Central do Brasil, Estatísticas de Meios de Pagamento (Portal de Dados Abertos) |
| Recurso | `MeiosdePagamentosMensalDA` (Pix, TED, boleto, cheque, DOC e TEC, mensal) |
| Acesso | API OData (Olinda), conectada direto no Power Query |
| Período | jan/2020 a nov/2026, com atualização mensal |
| Unidades | quantidade em milhares de transações e valor em R$ milhões, conforme a [documentação da API](https://olinda.bcb.gov.br/olinda/servico/MPV_DadosAbertos/versao/v1/documentacao) |

```
https://olinda.bcb.gov.br/olinda/servico/MPV_DadosAbertos/versao/v1/odata/MeiosdePagamentosMensalDA(AnoMes=@AnoMes)?@AnoMes='202001'&$format=json
```

O parâmetro `AnoMes` funciona como "a partir de": com `202001`, a API devolve todos os meses desde janeiro de 2020.

## Arquitetura

```
API do Banco Central (OData)
        │
        ▼
Data/  ── modelo semântico (Power Query + medidas DAX)   ← único lugar onde os dados e regras existem
        │   referência local (byPath)
        ▼
Dashboard/  ── relatório sem dados próprios (só visual)
```

- **Um modelo, um número.** Os dados, as transformações e as medidas ficam só em `Data/`. O dashboard lê o modelo por referência (`byPath` no `definition.pbir`), sem duplicar nenhuma regra de cálculo.
- **Power BI como código.** O projeto usa o formato PBIP, com o modelo em TMDL e o relatório em PBIR (arquivos de texto). Toda alteração de medida ou visual aparece no histórico do Git.
- **Cache fora do repositório.** O `.gitignore` exclui `cache.abf` e `localSettings.json`.

## Documentação e governança

- Cada medida e coluna tem **descrição, pasta de exibição, formato e visibilidade definidos no próprio modelo** (arquivos TMDL), que é a fonte da verdade.
- O **[dicionário de medidas e colunas](docs/dicionario_de_medidas.md)** é gerado a partir do modelo pelo script `docs/gerar_dicionario.py`, então documento e modelo não ficam desatualizados um em relação ao outro. Para atualizar: `python docs/gerar_dicionario.py`.
- Medidas organizadas em pastas: `1 - Base` (ocultas, alimentam as demais), `2 - Volume`, `3 - Indicadores`, `4 - Último mês` e `9 - Auxiliares` (ocultas).

## Medidas principais

| Medida | O que calcula |
|---|---|
| `Pix % da TED` | Valor do Pix dividido pelo valor da TED |
| `Participação Pix` | Valor do Pix sobre o total de todos os meios da base |
| `Ticket Pix (R$)` / `Ticket TED (R$)` | Valor médio por transação (valor em R$ mi × 1000 ÷ quantidade em mil) |
| `Var. Qtd TED desde nov/20` | Variação da quantidade de TEDs contra nov/2020, mês de lançamento do Pix |
| `... (últ. mês)` | Versões das medidas para o último mês do período filtrado, usadas nos cartões |

## Estrutura do repositório

```
meios_pagamentos/
├── Data/
│   ├── data_meios_pagamento.pbip
│   ├── data_meios_pagamento.SemanticModel/   # modelo, Power Query e medidas (TMDL)
│   └── data_meios_pagamento.Report/          # relatório de apoio do modelo
├── Dashboard/
│   ├── dashboard_meios_pagamento.pbip
│   └── dashboard_meios_pagamento.Report/     # dashboard (PBIR), ligado ao modelo de Data/
└── docs/
    ├── dashboard.png
    ├── dicionario_de_medidas.md     # gerado automaticamente a partir do modelo
    └── gerar_dicionario.py          # script que gera o dicionário
```

## Como reproduzir

1. Instale o [Power BI Desktop](https://powerbi.microsoft.com/desktop) (gratuito, Windows). Não é preciso conta.
2. Clone o repositório.
3. Abra `Data/data_meios_pagamento.pbip` e clique em **Atualizar** para buscar os dados na API do Banco Central. Salve e feche.
4. Abra `Dashboard/dashboard_meios_pagamento.pbip`.

Abra um arquivo de cada vez: os dois usam o mesmo modelo.

## Próximos passos

- [ ] **Análise preditiva:** projeção de quando o Pix passa a TED em valor (tendência + sazonalidade mensal, em Python).
- [ ] **Pix x cartão:** incorporar a base trimestral de cartões do Banco Central (crédito, débito, MDR e estabelecimentos credenciados).
- [ ] **Automação:** atualização mensal agendada.

---

Feito por [@larasborges](https://github.com/larasborges) · Dados: Banco Central do Brasil (dados abertos, licença ODbL)
