from datetime import datetime

with open("auth_con_hora.log") as archivo:
    lineas = archivo.readlines()

intentos = {}

for linea in lineas:
    if "Failed password" in linea:
        palabras = linea.split()
        ip = palabras[palabras.index("from") + 1]
        hora = datetime.strptime(palabras[2], "%H:%M:%S")

        if ip not in intentos:
            intentos[ip] = []          # lista vacía para una IP nueva
        intentos[ip].append(hora)      # agrega la hora a su lista

UMBRAL = 3      # fallos necesarios
VENTANA = 60    # segundos

for ip, horas in intentos.items():
    for i in range(len(horas) - UMBRAL + 1):
        primera = horas[i]
        ultima = horas[i + UMBRAL - 1]
        segundos = (ultima - primera).total_seconds()

        if segundos <= VENTANA:
            print("ALERTA:", ip, "-", UMBRAL, "fallos en", segundos, "segundos")
            break