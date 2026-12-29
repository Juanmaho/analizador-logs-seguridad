with open("auth_ejemplo.log") as archivo:
    lineas = archivo.readlines()

for linea in lineas:
    if "Failed password" in linea:
        palabras = linea.split()              # separa el texto en palabras
        posicion = palabras.index("from")     # busca dónde está "from"
        ip = palabras[posicion + 1]           # la IP es la palabra siguiente
        print("IP:", ip)