def calcular_risco(projeto):
    progresso = int(projeto.get("progresso", 0))

    if progresso < 30:
        return "danger"
    elif progresso < 60:
        return "warning"
    return "ok"
