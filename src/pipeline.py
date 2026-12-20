import pandas as pd
import os

# 1. Ingesta - leer datos crudos
print("1. Ingesta...")
df = pd.read_csv("data/raw/ventas.csv")
print(f"Registros: {len(df)}")

# 2. Limpieza - quitar nulos y duplicados
print("2. Limpieza...")
df = df.dropna()
df = df.drop_duplicates()
df = df[df["total"] > 0]
print(f"Registros limpios: {len(df)}")

# 3. Transformación - crear columna mes
print("3. Transformación...")
df["fecha"] = pd.to_datetime(df["fecha"])
df["mes"] = df["fecha"].dt.to_period("M").astype(str)

# 4. Agregación - ventas por mes
print("4. Agregación...")
reporte = df.groupby("mes")["total"].sum().reset_index()
os.makedirs("data/gold", exist_ok=True)
reporte.to_csv("data/gold/reporte_final.csv", index=False)
print("Listo! Reporte guardado en data/gold/reporte_final.csv")
