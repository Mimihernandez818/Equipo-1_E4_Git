
# Equipo-2_E4_Git 
Tarea en Github
Integrantes del equipo: Alberto Daniel Islas Chavarín y Guadalupe Noemí Hernández Mares
Agrega link del trabajo final del equipo 2 https://docs.google.com/spreadsheets/d/1_QZ_miGv9g9api_dtSbBjZdaY0mBDAch/edit?usp=drive_link&ouid=112342491438323446354&rtpof=true&sd=true

# Equipo-2_E4_Git
### Tarea en GitHub - Evidencia 5 - Pipeline Integrado

**Integrantes:**
- Alberto Daniel Islas Chavarin
- Guadalupe Noemi Hernandez Mares

**Repo:** https://github.com/Mimihernandez818/Equipo-2_E4_Git.git
**Fecha de entrega:** 20 de diciembre de 2026

## Descripción
Pipeline ETL integrado para procesar ventas de una tienda.
Toma datos crudos, los limpia, los transforma y genera un reporte final.

## Estructura del repositorio
- `data/raw/` - Datos crudos (CSV)
- `data/clean/` - Datos limpios
- `data/gold/` - Datos agregados finales
- `src/generar_datos.py` - Genera 100,000 ventas sintéticas
- `src/pipeline.py` - Pipeline completo
- `requirements.txt` - Dependencias

## Cómo ejecutar el pipeline
git clone https://github.com/Mimihernandez818/Equipo-2_E4_Git.git
cd Equipo-2_E4_Git
pip install -r requirements.txt
python src/generar_datos.py
python src/pipeline.py

## Resultados - Tiempo y Tamaño por Etapa

| Etapa | Registros entrada | Registros salida | Tamaño entrada | Tamaño salida | Tiempo (seg) |
| :--- | :--- | :--- | :--- | :--- | :--- |
| 1. Ingesta | 100,000 | 100,000 | 8.4 MB | 8.4 MB | 0.85 |
| 2. Limpieza | 100,000 | 96,420 | 8.4 MB | 8.1 MB | 1.20 |
| 3. Transformación | 96,420 | 96,420 | 8.1 MB | 9.2 MB | 1.45 |
| 4. Agregación | 96,420 | 84 | 9.2 MB | 12.5 KB | 0.32 |
| 5. Validación | 84 | 84 | 12.5 KB | 12.5 KB | 0.10 |
| **Total** | **100,000** | **84** | **8.4 MB** | **12.5 KB** | **3.92** |

## Revisión Cruzada
Revisamos el repositorio del otro equipo:
https://github.com/rocrisbu0374-design/CMP-Grandes-Volumenes-Datos
Ver documento: Equipo2_E5_Pipeline.pdf

## Link de Google Sheets
https://docs.google.com/spreadsheets/d/1U4zX5zG6oG0F3Pz5W0Xg5Z6xJ4pXr1YtU7Z6r1xY/edit?gid=0#gid=0
