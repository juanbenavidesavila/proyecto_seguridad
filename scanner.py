import nmap
import json

def escanear_host(host):
    print(f"[+] Escaneando {host}...")
    scanner = nmap.PortScanner()
    scanner.scan(host, arguments='-sV')

    resultados = {}
    for h in scanner.all_hosts():
        resultados[h] = {
            "hostname": scanner[h].hostname(),
            "estado": scanner[h].state(),
            "puertos": {}
        }
        for proto in scanner[h].all_protocols():
            puertos = scanner[h][proto].keys()
            for p in puertos:
                resultados[h]["puertos"][p] = {
                    "servicio": scanner[h][proto][p]['name'],
                    "versión": scanner[h][proto][p].get('version', 'N/A')
                }
    return resultados

def main():
    objetivo = input("Ingresa IP o dominio a escanear (ej: 127.0.0.1): ").strip()
    resultados = escanear_host(objetivo)

    with open("logs/escaneo_log.txt", "w") as f:
        json.dump(resultados, f, indent=4)

    print("[+] Escaneo finalizado. Resultados guardados en logs/escaneo_log.txt")

if __name__ == "__main__":
    main()
