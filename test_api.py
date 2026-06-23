import requests

BASE_URL = 'http://localhost:5000'

def probar_get():
    print("--- PROBANDO RUTA GET (HOME) ---")
    response = requests.get(f'{BASE_URL}/')
    print(f"Status Code: {response.status_code}")
    print("Respuesta:", response.json())
    print("\n")

def probar_post():
    print("--- PROBANDO RUTA POST (GENERAR GRAFO) ---")
    print("Esto puede tardar unos segundos mientras descarga el mapa...")
    

    payload = {
        "lugar": "Lince, Lima, Peru"
    }
    
    response = requests.post(f'{BASE_URL}/api/generar_grafo', json=payload)
    print(f"Status Code: {response.status_code}")
    print("Respuesta JSON:")
    
    # Imprimir la respuesta bonita
    import json
    print(json.dumps(response.json(), indent=4))

if __name__ == '__main__':
    probar_get()
    probar_post()
