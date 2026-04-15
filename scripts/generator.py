import os
import json
from parser import parse_markdown
from risk_engine import calcular_risco
from github_api import buscar_issues

PASTA = "projetos"
SAIDA = "docs/data.json"

def gerar():
    projetos = []

    for arquivo in os.listdir(PASTA):
        with open(f"{PASTA}/{arquivo}", encoding="utf-8") as f:
            data = parse_markdown(f.read())

            repo = data.get("repositorio", "")
            if repo:
                abertas, fechadas = buscar_issues(repo)
            else:
                abertas, fechadas = 0, 0

            data["issues_abertas"] = abertas
            data["issues_fechadas"] = fechadas
            data["status"] = calcular_risco(data)

            projetos.append(data)

    with open(SAIDA, "w", encoding="utf-8") as f:
        json.dump(projetos, f, indent=2, ensure_ascii=False)

    print("✅ Dashboard atualizado!")

if __name__ == "__main__":
    gerar()
