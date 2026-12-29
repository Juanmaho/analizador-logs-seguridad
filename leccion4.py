with open("auth_ejemplo.log") as archivo:
    lineas = archivo.readlines()

conteo = {}

for linea in lineas:
    if "Failed password" in linea:
        palabras = linea.split()
        posicion = palabras.index("from")
        ip = palabras[posicion + 1]
        conteo[ip] = conteo.get(ip, 0) + 1

print(conteo)