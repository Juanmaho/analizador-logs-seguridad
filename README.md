# Analizador de logs de seguridad

Herramienta en Python que analiza un log de autenticación, filtra los
intentos fallidos y registra a qué hora ocurrieron desde cada IP.
Si una IP falla 3 veces en 60 segundos o menos, genera una alerta de
posible fuerza bruta para su revisión.

## Ejecutar
py analizador.py

## Datos
auth_con_hora.log contiene registros ficticios de prueba.

## Limitaciones
- Analiza archivos; no monitorea en tiempo real.
- Un ataque lento puede pasar desapercibido.
- Asume registros en orden cronológico y del mismo día.

## Aprendizajes
Los archivos leccion*.py muestran el avance paso a paso.