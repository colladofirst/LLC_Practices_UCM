import numpy as np
import FUNCIONES4_LCC as f4
import FUNCIONES5_LCC as f5
import matplotlib.pyplot as plt

t=np.arange(0,14,2)
T=np.array([80,69.2,60.1,53.2,47,42.3,38.1],dtype=float)


#1. Realiza un ajuste polinómico de grados 1 a 4 y selecciona el mejor por RMSE

P,R,rmse = f4.Ajuste_Polinomico(t,T,4)

f4.Grafica_RMSE(rmse)

p_mejor=P[np.argmin(rmse)]

#2. Estima T en t=5.5 mediante la interpolación cuadrática, utilizando los 3 puntos más proximos

t_local=t[2:5]
T_local=T[2:5]

c=np.polyfit(t_local,T_local,2)
P_local=np.poly1d(c)

print(f"\nTemperatura en t=5.5: {P_local(5.5):.5f}")

#3.Ajusta los datos al modelo físico: T(t)=20+Ae^(-kt) --> ln(T(t)-20)=ln(A)-kt

T_log=np.log(T-20)

c=np.polyfit(t ,T_log ,1)
P_log=np.poly1d(c)

fig, ax=plt.subplots()

ax.set_title("Ecuación teórica linealizada")
ax.set_xlabel("t (min)")
ax.set_ylabel("ln(T-20)")

ax.scatter(t,T_log,color="orange", label="Puntos experimentales")
ax.plot(t,P_log(t),color="blue", label="Ajuste lineal")

ax.grid()
ax.legend()

print(f"El valor de A obtenido es: {np.exp(c[1]):.5f}\nEl valor de k obtenido es: {-c[0]:.5f}")

#4. Calcula T'(6) con diff centradas de orde 2 y 4. Compara los resultados con la derivada analítica del modelo exponencial.

def DT_analitica (t,k,A):
    return -k*A*np.exp(-k*t)

DT_6=DT_analitica(6, -c[0], np.exp(c[1]))

DT_6_2ce=f5.Derivada_datos(t,T,"2ce")[3]
DT_6_4ce=f5.Derivada_datos(t,T,"4ce")[3]

print(f"Residuo de 2ce:{(DT_6-DT_6_2ce): .5f}\nResiduo de 4ce:{(DT_6-DT_6_4ce): .5f}")

#5. Calcula \int (T(t)-20)dt entre 12 a 0

A=np.exp(c[1])
k=-c[0]

def T_int(t):
    return A*np.exp(-k*t)

I_datosT=f5.Integral_Datos(t, T-20, "T")
I_datosS13=f5.Integral_Datos(t, T-20, "S13")
I_datosS38=f5.Integral_Datos(t, T-20, "S38")

print(f"\nLa integral con Trapecios experimentalmente da como resultado: {I_datosT:.5f}")
print(f"\nLa integral con Simpson 1/3 experimentalmente da como resultado: {I_datosS13:.5f}")
print(f"\nLa integral con Simpson 3/8 experimentalmente da como resultado: {I_datosS38:.5f}")

I_T=f5.Integral_Extendida(T_int, 0, 12, 12, "T")
I_S13=f5.Integral_Extendida(T_int, 0, 12, 12, "S13")
I_S38=f5.Integral_Extendida(T_int, 0, 12, 12, "S38")

print(f"\nLa integral con Trapecios sobre modelo exponencial da como resultado: {I_T:.5f}")
print(f"\nLa integral con Simpson 1/3 sobre modelo exponencial da como resultado: {I_S13:.5f}")
print(f"\nLa integral con Simpson 3/8 sobre modelo exponencial da como resultado: {I_S38:.5f}")

I_analitica=A/k *(1-np.exp(-12*k))

print(f"\nLa integral analítica da como resultados: {I_analitica: .5f}")


f5.Plot_Integra_Datos(T_int, 0, 12, 12, "T")
f5.Plot_Integra_Datos(T_int, 0, 12, 12, "S13")
f5.Plot_Integra_Datos(T_int, 0, 12, 12, "S38")