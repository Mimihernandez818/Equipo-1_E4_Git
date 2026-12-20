import pandas as pd
import random
import os
from datetime import datetime, timedelta
os.makedirs("data/raw", exist_ok=True)

datos = []
inicio = datetime(2024, 1, 1)
for i in range(1000):
    fecha = inicio + timedelta(days=random.randint(0, 365))
    datos.append({
        "fecha": fecha.strftime("%Y-%m-%d"),
        "producto": random.choice(["Laptop", "Mouse", "Teclado", "Monitor"]),
        "total": random.randint(100, 5000)
    })

df = pd.DataFrame(datos)
df.to_csv("data/raw/ventas.csv", index=False)
print("Datos generados: 1000 ventas")
