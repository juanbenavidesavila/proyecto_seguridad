#  Automatización de Reconocimiento, Escaneo y Explotación Ética de Aplicaciones Web con Python

Diseñar, implementar y validar un conjunto de scripts en Python que permitan realizar de 
manera automatizada: 

    ● el reconocimiento de una superficie de ataque web, 
    ● el escaneo de servicios expuestos, 
    ● la explotación ética de vulnerabilidades comunes (SQLi y XSS), y 
    ● la generación de evidencias y reporte técnico, siguiendo principios de ética profesional, precisión técnica y documentación formal.

# Requsitos:

1. python
2. Json
3. Requests
4. Beautifulsoup4
5. nmap
6. python-nmap
7. python-docx

# estructura de Sftware:

proyecto_seguridad/
│
├── main.py
├── reconocimiento.py
├── scanner.py
├── sqli_tester.py
├── xss_checker.py
├── report_generator.py
├── logs/
│   ├── reconocimiento_log.json
│   ├── escaneo_log.txt
│   └── resultados_vulnerabilidades.json
└── evidencias/

# Intrucciones de Uso:

1. Abre la CMD
2. Navega hasta la carpeta del proyecto
3. Instala las librerias correspondientes: pip install requests beautifulsoup4 python-nmap python-docx
4. Corre el proyecto: python main.py
5. Veras el siguiente menu:

    --- MENÚ DE ESCANEO ÉTICO AUTOMATIZADO ---
    1. Reconocimiento de superficie de ataque
    2. Escaneo de servicios (puertos y versiones)
    3. Explotación de vulnerabilidades (SQLi)
    4. Explotación de vulnerabilidades (XSS)
    5. Generar informe final
    0. Salir

    Selecciona una opción: 1
    Ingresa la URL base (ej: http://testphp.vulnweb.com): http://testphp.vulnweb.com/  <--- Pon aquí la URL a Auditar

    [+] Escaneando rutas comunes...
    [+] Encontrada: http://testphp.vulnweb.com/admin
    [+] Detectando formularios HTML...
    [+] Extrayendo cabeceras HTTP...

    [+] Reconocimiento finalizado. Resultados guardados en logs/reconocimiento_log.json

    --- MENÚ DE ESCANEO ÉTICO AUTOMATIZADO ---
    1. Reconocimiento de superficie de ataque
    2. Escaneo de servicios (puertos y versiones)
    3. Explotación de vulnerabilidades (SQLi)
    4. Explotación de vulnerabilidades (XSS)
    5. Generar informe final
    0. Salir

    Selecciona una opción: 2
    Ingresa IP o dominio a escanear (ej: 127.0.0.1): 127.0.0.1  <--- Pon aquí la IP a Auditar

    [+] Escaneando 127.0.0.1...
    [+] Escaneo finalizado. Resultados guardados en logs/escaneo_log.txt

    --- MENÚ DE ESCANEO ÉTICO AUTOMATIZADO ---
    1. Reconocimiento de superficie de ataque
    2. Escaneo de servicios (puertos y versiones)
    3. Explotación de vulnerabilidades (SQLi)
    4. Explotación de vulnerabilidades (XSS)
    5. Generar informe final
    0. Salir

    Selecciona una opción: 3
    Ingresa la URL vulnerable con parámetros (ej: http://testphp.vulnweb.com/artists.php?artist=1): http://testphp.vulnweb.com/artists.php?artist=1  <--- Pon aquí la URL a Auditar

    [+] Probando SQLi en: http://testphp.vulnweb.com/artists.php?artist=1
    [!] Posible SQLi detectado con payload '' OR '1'='1' en parámetro 'artist'
    [!] Posible SQLi detectado con payload '' OR 1=1--' en parámetro 'artist'
    [!] Posible SQLi detectado con payload ''; DROP TABLE users--' en parámetro 'artist'
    [!] Posible SQLi detectado con payload '' OR 'a'='a' en parámetro 'artist'
    [+] Pruebas SQLi completadas. Resultados guardados en logs/sqli_resultados.json

    --- MENÚ DE ESCANEO ÉTICO AUTOMATIZADO ---
    1. Reconocimiento de superficie de ataque
    2. Escaneo de servicios (puertos y versiones)
    3. Explotación de vulnerabilidades (SQLi)
    4. Explotación de vulnerabilidades (XSS)
    5. Generar informe final
    0. Salir

    Selecciona una opción: 4
    Ingresa la URL vulnerable con parámetros (ej: http://testphp.vulnweb.com/search.php?query=test): http://testphp.vulnweb.com/search.php?test=abc  <--- Pon aquí la URL a Auditar

    [+] Probando XSS en: http://testphp.vulnweb.com/search.php?test=abc
    [!] Posible XSS detectado con payload ''><img src=x onerror=alert(1)>' en parámetro 'test'
    [+] Pruebas XSS completadas. Resultados guardados en logs/xss_resultados.json

    --- MENÚ DE ESCANEO ÉTICO AUTOMATIZADO ---
    1. Reconocimiento de superficie de ataque
    2. Escaneo de servicios (puertos y versiones)
    3. Explotación de vulnerabilidades (SQLi)
    4. Explotación de vulnerabilidades (XSS)
    5. Generar informe final
    0. Salir

    Selecciona una opción: 5
    [+] Informe generado: Informe_Seguridad.docx  
    
# EL INFORME SE GUARDARA AUTOMATICAMENTE EN LA RAIZ DEL PROYECTO "VER INFORME GENERADO EN LA RAIZ: Informe_Seguridad.docx

    --- MENÚ DE ESCANEO ÉTICO AUTOMATIZADO ---
    1. Reconocimiento de superficie de ataque
    2. Escaneo de servicios (puertos y versiones)
    3. Explotación de vulnerabilidades (SQLi)
    4. Explotación de vulnerabilidades (XSS)
    5. Generar informe final
    0. Salir
   
    Selecciona una opción: 0
    Saliendo del sistema...

# YA HAS TERMINADO LA USAR LA ERRAMIENTA DE ESACNEO AUTOAMIZADO Y GENERADO EL INFORME CORRECTAMENTE

# REFLEXIÓN ÉTICA

Durante el desarrollo de este proyecto me aseguré de que todas las pruebas fueran realizadas de manera ética y controlada, utilizando únicamente entornos de laboratorio diseñados para prácticas de seguridad ofensiva, como OWASP Juice Shop y testphp.vulnweb.com, lo que garantiza que no se afectó a sistemas reales ni se violaron principios legales o éticos. Esta experiencia me permitió comprender tanto el poder como las limitaciones de la automatización ofensiva: por un lado, facilita la detección rápida de vulnerabilidades comunes y la recolección de evidencias; por otro, requiere un análisis humano posterior para interpretar resultados, identificar falsos positivos y comprender el contexto real de los hallazgos. En todo momento tomé decisiones orientadas a la responsabilidad profesional, tales como limitar el alcance de los escaneos, documentar de forma estructurada cada hallazgo, implementar controles para evitar daños colaterales y redactar recomendaciones claras, reafirmando así mi compromiso con una práctica de ciberseguridad ética, precisa y responsable.

# Proyecto Creado por Juan Benavides Ávila para el curso de Hacking Ético