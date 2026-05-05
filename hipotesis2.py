# ============================================================
# HIPÓTESIS 2 - COMPARACIÓN DE LATENCIA ENTRE REDES
# Prueba U de Mann-Whitney (NO paramétrica)
# ============================================================

import pandas as pd
import matplotlib.pyplot as plt
import numpy as np
from scipy.stats import mannwhitneyu

# 1. Cargar datos
df = pd.read_csv("hipotesis2_tiempos.csv")

# 2. Separar grupos
X = df[df['red'] == 'X']['latencia']
Y = df[df['red'] == 'Y']['latencia']

# 3. Estadística descriptiva
print("="*50)
print("ESTADÍSTICA DESCRIPTIVA")
print("="*50)

print(f"\nRed X (n={len(X)}):")
print(f"  Media:   {X.mean():.2f} ms")
print(f"  Mediana: {X.median():.2f} ms")
print(f"  Std:     {X.std():.2f} ms")

print(f"\nRed Y (n={len(Y)}):")
print(f"  Media:   {Y.mean():.2f} ms")
print(f"  Mediana: {Y.median():.2f} ms")
print(f"  Std:     {Y.std():.2f} ms")

# 4. Prueba Mann-Whitney
# H1: Red X tiene MAYOR latencia que Red Y
print("\n" + "="*50)
print("PRUEBA U DE MANN-WHITNEY")
print("="*50)

stat, p_value = mannwhitneyu(X, Y, alternative='greater')

print(f"\nEstadístico U: {stat}")
print(f"p-valor:       {p_value:.6f}")

# 5. Tamaño de efecto (r)
n1 = len(X)
n2 = len(Y)
z = (stat - (n1*n2)/2) / np.sqrt((n1*n2*(n1+n2+1))/12)
r = abs(z) / np.sqrt(n1+n2)

print("\nTamaño de efecto (r):", round(r, 3))

# Interpretación del tamaño de efecto
if r < 0.3:
    efecto = "pequeño"
elif r < 0.5:
    efecto = "mediano"
else:
    efecto = "grande"

print("Interpretación del efecto:", efecto)

# 6. Decisión
print("\n" + "="*50)
print("DECISIÓN")
print("="*50)

alpha = 0.05

if p_value < alpha:
    print("\n✅ Se rechaza H₀")
    print("   Red X tiene MAYOR latencia que Red Y")
    print("   → Red Y es más eficiente")
else:
    print("\n❌ No se rechaza H₀")
    print("   No hay diferencia significativa")

# 7. Gráfico profesional
plt.figure(figsize=(8,6))

box = plt.boxplot(
    [X, Y],
    labels=['Red X', 'Red Y'],
    patch_artist=True,
    showmeans=True,
    meanprops={'marker': 'o', 'markerfacecolor': 'red', 'markersize': 8}
)

# Colores
box['boxes'][0].set_facecolor('#87CEFA')  # azul
box['boxes'][1].set_facecolor('#90EE90')  # verde

# Etiquetas
plt.title('Comparación de latencia: Red X vs Red Y', fontsize=14)
plt.ylabel('Latencia (ms)')
plt.grid(axis='y', alpha=0.3)

# Texto en gráfico
plt.text(1, X.max()+1, f'n={len(X)}\nMed={X.median():.0f}ms', ha='center')
plt.text(2, Y.max()+1, f'n={len(Y)}\nMed={Y.median():.0f}ms', ha='center')

plt.tight_layout()

# Guardar imagen
plt.savefig("hipotesis2_resultado.png", dpi=120)

plt.show()

print("\n📁 Imagen generada: hipotesis2_resultado.png")