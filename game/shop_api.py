import requests

BASE_URL = "https://dummyjson.com/products"

def fetch_items(limit: int = 3):
    params = {"limit": limit}  # param = “instrucción extra” al servidor
    res = requests.get(BASE_URL, params=params)
    res.raise_for_status()
    data = res.json()
    return data["products"]