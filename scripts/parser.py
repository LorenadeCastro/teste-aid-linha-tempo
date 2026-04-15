import re

def parse_markdown(conteudo):
    data = {}

    for linha in conteudo.split("\n"):
        if ":" in linha and not linha.startswith("#"):
            chave, valor = linha.split(":", 1)
            data[chave.strip()] = valor.strip()

    nome = re.search(r"# Projeto:\s*(.*)", conteudo)
    data["nome"] = nome.group(1) if nome else "Sem nome"

    timeline = []
    if "## Timeline" in conteudo:
        bloco = conteudo.split("## Timeline")[1]
        for linha in bloco.strip().split("\n"):
            if "|" in linha:
                data_, evento = linha.split("|")
                timeline.append({"data": data_, "evento": evento})

    data["timeline"] = timeline

    return data
