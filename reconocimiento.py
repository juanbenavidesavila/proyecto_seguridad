import requests
from bs4 import BeautifulSoup
import json
from urllib.parse import urljoin

RUTAS_COMUNES = ["/admin", "/login", "/config", "/dashboard", "/panel"]

def escanear_rutas_ocultas(base_url):
    print("\n[+] Escaneando rutas comunes...")
    encontradas = []
    for ruta in RUTAS_COMUNES:
        url = urljoin(base_url, ruta)
        try:
            r = requests.get(url)
            if r.status_code == 200:
                print(f"  [+] Encontrada: {url}")
                encontradas.append(url)
        except:
            pass
    return encontradas

def detectar_formularios(base_url):
    print("[+] Detectando formularios HTML...")
    r = requests.get(base_url)
    soup = BeautifulSoup(r.text, "html.parser")
    formularios = soup.find_all("form")
    detalles = []
    for f in formularios:
        action = f.get("action")
        method = f.get("method")
        inputs = [i.get("name") for i in f.find_all("input") if i.get("name")]
        detalles.append({"action": action, "method": method, "inputs": inputs})
    return detalles

def extraer_cabeceras(base_url):
    print("[+] Extrayendo cabeceras HTTP...")
    r = requests.get(base_url)
    return dict(r.headers)

def main():
    base_url = input("Ingresa la URL base (ej: http://testphp.vulnweb.com): ").strip()
    
    resultado = {
        "rutas_ocultas": escanear_rutas_ocultas(base_url),
        "formularios": detectar_formularios(base_url),
        "cabeceras_http": extraer_cabeceras(base_url)
    }

    with open("logs/reconocimiento_log.json", "w") as f:
        json.dump(resultado, f, indent=4)

    print("\n[+] Reconocimiento finalizado. Resultados guardados en logs/reconocimiento_log.json")

if __name__ == "__main__":
    main()
