print ("EMPEZANDO EL SCRIPT")
import re
import csv
from collections import Counter

ARCHIVO_LOG = "auth.log"
ARCHIVO_CSV = "reporte.csv"
UMBRAL_SOSPECHOSO = 3  # a partir de cuántos fallos avisamos

def analizar_log(ruta_archivo):
    ip_fallos = Counter()

    with open(ruta_archivo, "r") as f:
        for linea in f:
            if "Failed password" in linea:
             match = re.search(r'(\d{1,3}\.\d{1,3}\.\d{1,3}\.\d{1,3})', linea)
        if match:
            ip = match.group(1)
            ip_fallos[ip] += 1
            return ip_fallos

def mostrar_resultados(ip_fallos):
    print("=== Reporte de intentos fallidos por IP ===\n")
    for ip, cantidad in ip_fallos.most_common():
        alerta = " ⚠️ SOSPECHOSO" if cantidad >= UMBRAL_SOSPECHOSO else ""
        print(f"{ip}: {cantidad} intentos fallidos{alerta}")

def guardar_csv(ip_fallos, ruta_csv):
    with open(ruta_csv, "w", newline="") as f:
        escritor = csv.writer(f)
        escritor.writerow(["IP", "Intentos fallidos", "Sospechoso"])  # cabecera

    for ip, cantidad in ip_fallos.most_common():
                        sospechoso = "SI" if cantidad >= UMBRAL_SOSPECHOSO else "NO"
                        escritor.writerow([ip, cantidad, sospechoso])
                        print(f"\n✅ Reporte guardado en '{ruta_csv}'")

if __name__ == "__main__":
     resultados= analizar_log (ARCHIVO_LOG)
     mostrar_resultados(resultados)
     guardar_csv(resultados, ARCHIVO_CSV)                  