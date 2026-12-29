with open("auth_ejemplo.log") as archivo:
    lineas = archivo.readlines()

conteo = {}

for linea in lineas:
    if "Failed password" in linea:
        palabras = linea.split()
        posicion = palabras.index("from")
        ip = palabras[posicion + 1]
        conteo[ip] = conteo.get(ip, 0) + 1

# Mínimo de intentos fallidos por IP para generar una alerta
UMBRAL = 3

for ip, cantidad in conteo.items():
    if cantidad >= UMBRAL:
        print("ALERTA: posible ataque fuerza bruta desde", ip, "-", cantidad, "intentos")