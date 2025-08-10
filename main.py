import os

def menu():
    while True:
        print("\n--- MENÚ DE ESCANEO ÉTICO AUTOMATIZADO ---")
        print("1. Reconocimiento de superficie de ataque")
        print("2. Escaneo de servicios (puertos y versiones)")
        print("3. Explotación de vulnerabilidades (SQLi)")
        print("4. Explotación de vulnerabilidades (XSS)")
        print("5. Generar informe final")
        print("0. Salir")

        opcion = input("Selecciona una opción: ")

        if opcion == "1":
            os.system("python reconocimiento.py")
        elif opcion == "2":
            os.system("python scanner.py")
        elif opcion == "3":
            os.system("python sqli_tester.py")
        elif opcion == "4":
            os.system("python xss_checker.py")
        elif opcion == "5":
            os.system("python report_generator.py")
        elif opcion == "0":
            print("Saliendo del sistema...")
            break
        else:
            print("Opción inválida. Intenta nuevamente.")

if __name__ == "__main__":
    menu()
