# Una variable guarda un dato
servidor = "servidor-pruebas"

# Una lista guarda varios datos
lineas = [
    "Accepted password for juan from 192.0.2.10",
    "Failed password for root from 203.0.113.45",
    "Failed password for admin from 203.0.113.45",
    "Accepted password for maria from 192.0.2.22",
    "Failed password for test from 198.51.100.7",
]

print("Analizando", servidor)

# for recorre la lista, una línea a la vez
for linea in lineas:
    # if decide qué hacer según una condición
    if "Failed password" in linea:
        print("ALERTA:", linea)

        #Validacion y Conteo de Error de Autenticacion

lineas = [
    "Accepted password for juan from 192.0.2.10",
    "Failed password for root from 203.0.113.45",
    "Failed password for admin from 203.0.113.45",
    "Accepted password for maria from 192.0.2.22",
    "Failed password for test from 198.51.100.7",
]

intentos_fallidos = 0                  # 1. Empieza en cero, ANTES del for

for linea in lineas:        # 2. Revisa una fruta a la vez
    if "Failed password" in linea:    # 3. Pregunta si es un mango
        intentos_fallidos += 1         # 4. Si lo es, suma uno

print("Intentos fallidos:", intentos_fallidos)    # 5. Al terminar, muestra el total