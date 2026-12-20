# Equipo-1_E4_Git (Equipo 2)

Tarea en GitHub - Evidencia 5 - Pipeline Integrado

**Integrantes:**
* Alberto Daniel Islas Chavarín
* Guadalupe Noemí Hernández Mares

**Fecha de entrega:** 20 de diciembre de 2026  
🔗 **Enlace al trabajo final (Drive):** [Ver documento en Google Sheets](https://google.com)

---

## 🚀 Instrucciones para ejecutar el pipeline completo

Para replicar y ejecutar todo el flujo de datos de principio a fin, sigue estos pasos en tu terminal o en Google Colab:

### 1. Clonar el repositorio
```bash
git clone https://github.com
cd Equipo-1_E4_Git
```

### 2. Instalar dependencias
```bash
pip install -r requirements.txt
```

### 3. Ejecutar las etapas del pipeline
Corre los scripts de la carpeta `src/` en el siguiente orden:

1. **Generación de datos crudos (`raw`):**
   ```bash
   python src/generar_datos.py
   ```
2. **Ingesta, limpieza, transformación y agregación (`gold`):**
   ```bash
   python src/pipeline.py
   ```

---

## 📊 Reporte de tiempo y tamaño de los datos por etapa

Métricas obtenidas al ejecutar el pipeline completo:

| Etapa del Pipeline | Script / Salida | Tiempo de ejecución | Tamaño del archivo | Registros (Filas) |
| :--- | :--- | :--- | :--- | :--- |
| **1. Generación de datos crudos** | `src/generar_datos.py` → `data/raw/ventas.csv` | 0.731 s | 23 KB | 1,000 filas |
| **2. Limpieza, transformación y agregación** | `src/pipeline.py` → `data/gold/reporte_final.csv` | 0.748 s | 190 Bytes | 12 filas |
| **Total del Pipeline** | Ejecución completa | **1.479 s** | — | — |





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
Pendiente de revisación
https://github.com/rocrisbu0374-design/CMP-Grandes-Volumenes-Datos


## Link de Google Sheets
Pendiente
