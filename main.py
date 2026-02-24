import json
import requests

URL = "https://dummyjson.com/products"
params = {"limit": 3}

response = requests.get(URL, params=params)
response.raise_for_status()  # si falla la API, aquí truena con mensaje claro

data = response.json()

print("URL final:", response.url)
print("Productos recibidos:", len(data["products"]))

# Guardar “prueba” en un archivo JSON
with open("inventory.json", "w", encoding="utf-8") as f:
    json.dump(data, f, ensure_ascii=False, indent=2)

print("Guardado: inventory.json")