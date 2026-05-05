# ============================================================
# HIPÓTESIS 4 - CORRELACIÓN DE PEARSON
# ============================================================

import pandas as pd
import matplotlib.pyplot as plt
from scipy.stats import pearsonr

# 1. Cargar datos
df = pd.read_csv("hipotesis4_correlacion.csv")

x = df['usabilidad']
y = df['satisfaccion']

# 2. Correlación
corr, p = pearsonr(x, y)

print("\n=== CORRELACIÓN ===")
print("r =", corr)
print("p =", p)

# 3. Decisión
alpha = 0.05
if p < alpha:
    print("✅ Existe correlación significativa")
else:
    print("❌ No hay correlación significativa")

# 4. Gráfico
plt.figure()
plt.scatter(x, y)

# línea de tendencia
m, b = pd.Series(x).corr(pd.Series(y)), y.mean()
plt.plot(x, [corr*i for i in x], linestyle='--')

plt.title("Relación entre solicitudes y tiempo")
plt.xlabel("Solicitudes")
plt.ylabel("Tiempo")
plt.grid()

plt.savefig("hipotesis4_resultado.png", dpi=120)
plt.show()