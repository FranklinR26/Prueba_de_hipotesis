# =========================
# HIPÓTESIS 1 - T STUDENT PAREADA
# =========================

import pandas as pd
import matplotlib.pyplot as plt
from scipy.stats import ttest_rel, shapiro

# 1. Cargar datos
df = pd.read_csv("hipotesis1_tiempos.csv", sep=";")

# 2. Estadística descriptiva
print("=== ESTADÍSTICA DESCRIPTIVA ===")
print(df.describe())

# 3. Verificación de normalidad
print("\n=== PRUEBA DE NORMALIDAD (Shapiro-Wilk) ===")
stat_pre, p_pre = shapiro(df['tiempo_sin_agente'])
stat_post, p_post = shapiro(df['tiempo_con_agente'])

print("p-valor sin agente:", p_pre)
print("p-valor con agente:", p_post)

# 4. Prueba T de Student pareada
print("\n=== PRUEBA T PAREADA ===")
t_stat, p_value = ttest_rel(df['tiempo_sin_agente'], df['tiempo_con_agente'])

print("t =", t_stat)
print("p =", p_value)

# 5. Interpretación automática
alpha = 0.05

print("\n=== INTERPRETACIÓN ===")
if p_value < alpha:
    print("Se rechaza H0: Existe diferencia significativa.")
    print("El agente mejora la eficiencia (reduce el tiempo).")
else:
    print("No se rechaza H0: No hay evidencia suficiente.")

# 6. Gráfico
plt.boxplot([df['tiempo_sin_agente'], df['tiempo_con_agente']])
plt.xticks([1,2], ['Sin agente', 'Con agente'])
plt.title("Comparación de tiempos de revisión de correos")
plt.ylabel("Minutos")
plt.grid()
plt.show()