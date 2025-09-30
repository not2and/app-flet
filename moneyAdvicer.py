import requests

def pegar_cotacao(moeda):
    if not isinstance(moeda, str):
        return None

    moeda = moeda.strip().upper()
    if not moeda or not moeda.isalpha() or len(moeda) > 5:
        return None

    try:
        url = f"https://economia.awesomeapi.com.br/json/last/{moeda}-BRL"
        resposta = requests.get(url, timeout=8)
        resposta.raise_for_status()
        dados = resposta.json()
        chave = f"{moeda}BRL"
        if chave not in dados:
            return None
        return float(dados[chave]["bid"])
    except (requests.RequestException, ValueError, KeyError, TypeError):
        return None