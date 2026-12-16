import numpy as np
import FUNCIONES4_LCC as f4
import FUNCIONES5_LCC as f5

t = np.arange(7, dtype=float)
x = np.array([0.02, 0.84, 1.53, 2.24, 2.81, 3.32, 3.73])
t_obj = 2.5

# 1. Interpolación cuadrática con los nodos t = 1, 2, 3
t_local = t[1:4]
x_local = x[1:4]

p_local = np.poly1d(np.polyfit(t_local, x_local, 2))
print(f"Interpolación local: x({t_obj}) = {p_local(t_obj):.5f} m")

P,R,rmse=f4.Ajuste_Polinomico(t, x, 4)

rmse_min=np.min(rmse)
p_mejor=P[np.argmin(rmse)]

print(f"Estimación con polinomio local en x(2.5):{p_mejor(2.5):.5f}")

D_2ce=f5.Derivada_datos(t, x, "2ce")

dp_mejor=np.polyder(p_mejor)

print(f"Derivada estimada en t=3s:\n-Método 2ce:{D_2ce[3]:.5f}\n-Derivada polinomio global:{dp_mejor(3):.5f}")

I_S13=f5.Integral_Datos(t, x, "S13")

I_p=f5.Integral_Extendida(p_mejor, 0, 6, len(t)-1, "S13")

print(f"Integral estimada:\n-Simpson 1/3 sobre los datos: {I_S13:.6f}\n-Simpson 1/3 sobre polinomio: {I_p:.6f}")


