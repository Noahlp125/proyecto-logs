# Detector de IPs sospechosas en logs de autenticación

Script en Python que analiza un archivo de logs de autenticación (estilo SSH/auth.log) 
y detecta direcciones IP con múltiples intentos de acceso fallidos, marcándolas como 
sospechosas a partir de un umbral configurable.

## Cómo funciona

1. Lee el archivo de logs línea por línea
2. Detecta las líneas que contienen intentos fallidos (Failed password)
3. Extrae la dirección IP de cada línea mediante expresiones regulares
4. Cuenta cuántas veces aparece cada IP
5. Genera un reporte ordenado de mayor a menor número de intentos, marcando 
   como ⚠️ SOSPECHOSO las IPs que superan el umbral definido

   ## Uso

   \\\bash
   python3 detectar_ips.py
   \\\

   Por defecto, analiza el archivo auth.log en el mismo directorio.

   ## Exportación a CSV
   Además de mostrar el reporte en pantalla, el script genera automáticamente un archivo "reporte.csv" con los mismos resultados, lsto para abrir en Excel o Google Sheets.

   El CSV incluye tres columnas:
   | Columna | Descripción |
   |---|---|
   | IP | Dirección IP detectada en los logs |
   | Intentos fallidos | Número total de intentos de acceso fallidos |
   | Sospechoso | 'SI' si supera el umbral configurado,'NO' en caso contrario |

   ### Ejemplo de reporte.csv

    \\\
    IP,Intentos fallidos,Sospechoso
    192.168.1.50,3,SI
    45.33.12.9,3,SI
    \\\

     Esto permite compartir el reporte con otros equipos (por ejemplo, IT o 
     dirección) sin que necesiten acceso a la terminal ni conocimientos técnicos.

   ## Ejemplo de salida

   \\\
   === Reporte de intentos fallidos por IP ===

   192.168.1.50: 3 intentos fallidos ⚠️ SOSPECHOSO
   45.33.12.9: 3 intentos fallidos ⚠️ SOSPECHOSO
   \\\

   ## Tecnologías

   - Python 3
   - Módulos estándar: re (expresiones regulares), collections.Counter

   ## Próximas mejoras

   - [X] Exportar el reporte a CSV
   - [ ] Recibir el archivo de log como argumento por línea de comandos
   - [ ] Soporte para múltiples formatos de log (no solo SSH)
