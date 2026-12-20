Equipo 2 - Evidencia 5: Pipeline Integrado

Objetivo

Desarrollar un pipeline reproducible de procesamiento y análisis de datos (ETL) que retoma información histórica de casos de COVID-19 en México
proveniente de la Dirección General de Epidemiología (DGE) de la Secretaría de Salud
así como conjuntos de datos sintéticos de prueba (ventas.csv), con el fin de automatizar la ingesta, limpieza, transformación y generación de reportes ejecutivos finales.

Integrantes: Alberto Daniel Islas Chavarín y Guadalupe Noemí Hernández Mares
Fecha de entrega: 20 de diciembre de 2026
Repositorio: https://github.com/Mimihernandez818/Equipo-1_E4_Git
Entregable en Google Sheets:https://docs.google.com/spreadsheets/d/1_QZ_miGv9g9api_dtSbBjZdaY0mBDAch/editusp=drive_link&ouid=112342491438323446354&rtpof=true&sd=true

1° Estructura del repositorio

1. data/raw/ - Datos crudos (CSV)
2. data/clean/ - Datos limpios
3. data/gold/ - Datos agregados finales
4. src/generar_datos.py - Genera ventas sintéticas
5. src/pipeline.py - Pipeline completo
6. dashboard_ejecutivo_covid_1000_registros.xlsx - Reporte ejecutivo de casos COVID-19
7. requirements.txt - Dependencias

2° Instrucciones para ejecutar el pipeline completo

Para replicar el flujo de datos de principio a fin, ejecuta los siguientes comandos en tu terminal o en Google Colab:

1. Clonar el repositorio e ingresar a la carpeta

git clone https://github.com/Mimihernandez818/Equipo-1_E4_Git.git
cd Equipo-1_E4_Git
2. Instalar dependencias

pip install -r requirements.txt
3. Ejecutar los scripts en orden

python src/generar_datos.py
python src/pipeline.py
3° Reporte de tiempo y tamaño de los datos por etapa


Etapa	Script ejecutado	Archivo generado	Tiempo	Tamaño	Filas
1. Generación de datos crudos
	src/generar_datos.py	data/raw/ventas.csv	0.731 s	23 KB	1,000
2. Limpieza, transformación y agregación
	src/pipeline.py	data/gold/reporte_final.csv	0.748 s	190 Bytes	12
Total del pipeline
	Ejecución completa	raw a gold	1.479 s	-	-

3° Reporte de tiempo y tamaño de los datos por etapaExportar a Hojas de cálculo
