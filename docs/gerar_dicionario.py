"""
Gera o dicionário de medidas e colunas a partir do modelo do Power BI (arquivos TMDL).

A fonte da verdade é o próprio modelo:
  - a descrição de cada medida/coluna fica na linha "///" acima dela;
  - pasta de exibição, formato e visibilidade são propriedades do TMDL;
  - a explicação passo a passo fica na anotação "Doc_Passos" (lista JSON).

Uso (na pasta raiz do repositório):
    python docs/gerar_dicionario.py

Saída: docs/dicionario_de_medidas.md
"""
import json
import re
from datetime import date
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
TABELAS = RAIZ / "Data" / "data_meios_pagamento.SemanticModel" / "definition" / "tables"
SAIDA = RAIZ / "docs" / "dicionario_de_medidas.md"


def ler_objetos(arquivo):
    """Lê um arquivo TMDL e devolve as medidas e as colunas com as suas propriedades."""
    tabela = None
    objetos = []
    atual = None
    descricao = []

    for linha in arquivo.read_text(encoding="utf-8").splitlines():
        if linha.startswith("table "):
            tabela = linha[6:].strip()
            continue

        # Descrição: linhas "///" logo acima da medida/coluna
        if linha.startswith("\t///"):
            descricao.append(linha[4:].strip())
            continue

        inicio = re.match(r"^\t(measure|column) ('([^']+)'|[^ =]+)\s*(=\s*(.*))?$", linha)
        if inicio:
            tipo = "Medida" if inicio.group(1) == "measure" else "Coluna"
            nome = inicio.group(3) or inicio.group(2)
            formula = (inicio.group(5) or "").strip()
            atual = {"tipo": tipo, "tabela": tabela, "nome": nome, "descricao": " ".join(descricao),
                     "formula": [formula] if formula else [], "formato": "-", "pasta": "-",
                     "oculta": False, "passos": [], "calculada": bool(inicio.group(4))}
            objetos.append(atual)
            descricao = []
            continue

        if linha.startswith("\t") and not linha.startswith("\t\t"):
            atual = None  # outro objeto da tabela (partition, hierarchy...)
            descricao = []
            continue
        if atual is None:
            continue

        if linha.startswith("\t\t\t"):  # continuação de fórmula com várias linhas
            atual["formula"].append(linha[3:])
        elif linha.startswith("\t\tformatString:"):
            atual["formato"] = linha.split(":", 1)[1].strip()
        elif linha.startswith("\t\tdisplayFolder:"):
            atual["pasta"] = linha.split(":", 1)[1].strip().replace("\\", " › ")
        elif linha.strip() == "isHidden":
            atual["oculta"] = True
        elif linha.startswith("\t\tannotation Doc_Passos ="):
            atual["passos"] = json.loads(linha.split("=", 1)[1])

    for obj in objetos:
        obj["formula"] = "\n".join(obj["formula"]).strip()
    return objetos


def ancora(nome):
    return re.sub(r"[^\w\- ]", "", nome.lower()).strip().replace(" ", "-")


def montar_markdown(objetos):
    medidas = sorted([o for o in objetos if o["tipo"] == "Medida"], key=lambda o: (o["pasta"], o["nome"]))
    colunas = [o for o in objetos if o["tipo"] == "Coluna"]
    md = ["# Dicionário de medidas e colunas", "",
          f"Gerado automaticamente a partir do modelo semântico em {date.today():%d/%m/%Y} "
          "pelo script `docs/gerar_dicionario.py`. Não edite este arquivo à mão: "
          "altere a descrição no Power BI e rode o script de novo.", "",
          "## Índice de medidas", "",
          "| Pasta | Medida | Visibilidade |", "|---|---|---|"]
    for m in medidas:
        vis = "Oculta" if m["oculta"] else "Visível"
        md.append(f"| {m['pasta']} | [{m['nome']}](#{ancora(m['nome'])}) | {vis} |")

    md += ["", "## Medidas", ""]
    for m in medidas:
        md += [f"### {m['nome']}", "",
               "| Pasta | Formato | Visibilidade |", "|---|---|---|",
               f"| {m['pasta']} | `{m['formato']}` | {'Oculta' if m['oculta'] else 'Visível'} |", "",
               "**Descrição**", "", m["descricao"] or "_Sem descrição. Preencha no Power BI._", "",
               "**Fórmula DAX**", "", "```dax", m["formula"], "```", ""]
        if m["passos"]:
            md += ["**Explicação passo a passo**", "", "| Elemento | O que faz |", "|---|---|"]
            md += [f"| `{e}` | {o} |" for e, o in m["passos"]]
            md.append("")

    md += ["## Colunas", "", "| Tabela | Coluna | Tipo | Descrição |", "|---|---|---|---|"]
    for c in colunas:
        tipo = "Calculada (DAX)" if c["calculada"] else "Da fonte"
        md.append(f"| {c['tabela']} | {c['nome']} | {tipo} | {c['descricao'] or '-'} |")
    md.append("")
    return "\n".join(md)


def main():
    objetos = []
    for arquivo in sorted(TABELAS.glob("*.tmdl")):
        if arquivo.stem.startswith(("LocalDateTable", "DateTableTemplate")):
            continue  # tabelas de data automáticas do Power BI
        objetos += ler_objetos(arquivo)
    SAIDA.write_text(montar_markdown(objetos), encoding="utf-8")
    n_med = sum(o["tipo"] == "Medida" for o in objetos)
    sem_desc = [o["nome"] for o in objetos if not o["descricao"]]
    print(f"Dicionário gerado: {SAIDA.relative_to(RAIZ)} ({n_med} medidas)")
    if sem_desc:
        print("Sem descrição:", ", ".join(sem_desc))


if __name__ == "__main__":
    main()
