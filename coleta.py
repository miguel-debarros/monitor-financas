import requests
from datetime import datetime

URL_BASE =  "https://api.bcb.gov.br/dados/serie/bcdata.sgs.{codigo}/dados?formato=json"

def buscar_serie(codigo: int, data_inicio: str, data_fim: str) -> list[dict]:
    url = f"{URL_BASE.format(codigo=codigo)}&dataInicial={data_inicio}&dataFinal={data_fim}"

    try:
        resposta = requests.get(url, timeout=10)
        resposta.raise_for_status()
        dados = resposta.json()
    except requests.exceptions.RequestException as e:
        print(f"Erro ao buscar a série {codigo}: {e}")
        return []

    lista_dados = []

    for item in dados:
        lista_dados.append({
            "data": datetime.strptime(item["data"], "%d/%m/%Y"),
            "valor": float(item["valor"].replace(",", ".")),
        })

    return lista_dados

URL_ULTIMOS = "https://api.bcb.gov.br/dados/serie/bcdata.sgs.{codigo}/dados/ultimos/{n}?formato=json"

def coletar_ultimos(codigo: int, n: int) -> list[dict]:
    url = URL_ULTIMOS.format(codigo = codigo, n = n)

    try:
        resposta = requests.get(url, timeout = 10)
        resposta.raise_for_status()
        dados = resposta.json()
    except requests.exceptions.RequestException as e:
        print(f"Erro ao buscar os {n} valores da série {codigo}: {e}")
        return []

    lista = []

    for item in dados:
        lista.append({            
            "data": datetime.strptime(item["data"], "%d/%m/%Y"),
            "valor": float(item["valor"].replace(",", "."))
        })

    return lista
