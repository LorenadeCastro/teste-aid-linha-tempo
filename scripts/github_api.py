import requests

def buscar_issues(repo):
    url = f"https://api.github.com/repos/{repo}/issues"

    response = requests.get(url)
    issues = response.json()

    abertas = len([i for i in issues if i["state"] == "open"])
    fechadas = len([i for i in issues if i["state"] == "closed"])

    return abertas, fechadas
