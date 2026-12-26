import requests

def get_list(url: str) -> list:
    response = requests.get(url, timeout=3)
    response.raise_for_status()
    return response.json()
