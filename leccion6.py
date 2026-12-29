from datetime import datetime

linea1 = "Dec 28 10:10:00 Failed password for root from 203.0.113.45"
linea2 = "Dec 28 10:15:59 Failed password for root from 203.0.113.45"

hora1 = datetime.strptime(linea1.split()[2], "%H:%M:%S")
hora2 = datetime.strptime(linea2.split()[2], "%H:%M:%S")

diferencia = (hora2 - hora1).total_seconds()
print("Segundos entre intentos:", diferencia)

#Se define una ventana de tiempo para determinar si los intentos son sospechosos o normales.

VENTANA = 60   # segundos

if diferencia <= VENTANA:
    print("Sospechoso: intentos muy seguidos")
else:
    print("Normal: intentos separados")

# linea1.split()[2] toma la tercera palabra, la hora (recordar que se cuenta desde 0).
# strptime convierte ese texto en una hora con la que se puede calcular.
# %H:%M:%S indica el formato horas:minutos:segundos.