# ============================================================
# HIPÓTESIS 3 - ANOVA
# Comparación entre múltiples grupos
# ============================================================

import pandas as pd
import matplotlib.pyplot as plt
from scipy.stats import f_oneway, shapiro, levene

# 1. Cargar datos
df = pd.read_csv("hipotesis3_anova.csv")

aes = df[df['algoritmo'] == 'AES']['cpu']
rsa = df[df['algoritmo'] == 'RSA']['cpu']
chacha = df[df['algoritmo'] == 'ChaCha']['cpu']

# 2. Estadística descriptiva
print("\n=== ESTADÍSTICA DESCRIPTIVA ===")
print("AES:", aes.describe())
print("\nRSA:", rsa.describe())
print("\nChaCha:", chacha.describe())

# 3. Supuestos
print("\n=== SUPUESTOS ===")
print("Normalidad AES:", shapiro(aes))
print("Normalidad RSA:", shapiro(rsa))
print("Normalidad ChaCha:", shapiro(chacha))
print("Homogeneidad:", levene(aes, rsa, chacha))

# 4. ANOVA
f, p = f_oneway(aes, rsa, chacha)

print("\n=== ANOVA ===")
print("F =", f)
print("p =", p)

# 5. Decisión
alpha = 0.05
if p < alpha:
    print("✅ Se rechaza H0: Existen diferencias")
else:
    print("❌ No hay diferencias significativas")

# 6. Gráfico
plt.figure()
plt.boxplot([aes, rsa, chacha], labels=['AES', 'RSA', 'ChaCha'])
plt.title("Comparación de consumo CPU")
plt.ylabel("CPU (%)")
plt.grid()

plt.savefig("hipotesis3_resultado.png", dpi=120)
plt.show()