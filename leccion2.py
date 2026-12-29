# Una variable guarda un dato
servidor = "servidor-pruebas"

# Una lista guarda varios datos
with open("auth_ejemplo.log") as archivo:
    lineas = archivo.readlines()

print("Analizando", servidor)

# for recorre la lista, una línea a la vez
for linea in lineas:
    # if decide qué hacer según una condición
    if "Failed password" in linea:
        print("ALERTA:", linea)

        #Validacion y Conteo de Error de Autenticacion

with open("auth_ejemplo.log") as archivo:
    lineas = archivo.readlines()

intentos_fallidos = 0                  # 1. Empieza en cero, ANTES del for

for linea in lineas:        # 2. Revisa una fruta a la vez
    if "Failed password" in linea:    # 3. Pregunta si es un mango
        intentos_fallidos += 1         # 4. Si lo es, suma uno

print("Intentos fallidos:", intentos_fallidos)    # 5. Al terminar, muestra el total

intentos_aceptados = 0                  # 1. Empieza en cero, ANTES del for

for linea in lineas:        # 2. Revisa una fruta a la vez
    if "Accepted password" in linea:    # 3. Pregunta si es un mango
        intentos_aceptados += 1         # 4. Si lo es, suma uno

print("Intentos aceptados:", intentos_aceptados)    # 5. Al terminar, muestra el total