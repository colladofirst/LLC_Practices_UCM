import numpy as np
import matplotlib.pyplot as plt
import FUNCIONES4_LCC as f4
import FUNCIONES5_LCC as f5

t = np.arange(0,13)

A = np.array([10.12,8.15,6.75,5.42,4.53,3.65,
              3.05,2.43,2.06,1.62,1.38,1.08,0.91])

#1. Realiza ajuste polinómico de grados 1 a 6. Representa sus RMSE y selecciona el mejor

P,R, rmse= f4.Ajuste_Polinomico(t, A, 6)

f4.Grafica_RMSE(rmse)

p_mejor=P[np.argmin(rmse)]

print(np.argmin(rmse), min(rmse))

#2. La teoría predice A0e^(-\gamma t). Pridce A_0 y \gamma con linealizacion--> ln(A(T))=ln(A_0) -\gamma t

A_log=np.log(A)

c=np.polyfit(t,A_log,1)
P_log=np.poly1d(c)

fig,ax=plt.subplots()

ax.set_title("Ecuación linealizada")
ax.set_xlabel("t")
ax.set_ylabel("Log A(t)")

ax.scatter(t,A_log,label="Puntos experimentales", color="orange")
ax.plot(t,P_log(t), label="Recta Ajustada")

A_0=np.exp(c[1])
gamma=-c[0]

print(f"Valor de A_0 = {A_0:.5f}\nValor de gamma={gamma:.5f}")

#Estima la amplitud en t=4.5 mediante

#a) Interpolacion lineal local.
t_local=t[4:6]
A_local=A[t[4:6]]

c_local=np.polyfit(t_local,A_local,1)

P_local=np.poly1d(c_local)

print(f"\nAmplitud estimada linelamente de manera local: {P_local(4.5):.5f}")

#b) Interpolacion cúbica local

tc_local = t[3:7]
Ac_local = A[3:7]

cc_local = np.polyfit(tc_local, Ac_local, 3)
Pc_local = np.poly1d(cc_local)

print(Pc_local(4.5))
print(f"\nAmplitud estimada cubicamente de manera local: {Pc_local(4.5):.5f}")

#c)El mejor ajuste polinomico

print(f"\nAmplitud estimada con el mejor polinomio global: {p_mejor(4.5):.5f}")

#d)El modelo exponencial

def A_exp(t):
    return A_0*np.exp(-gamma*t)

print(f"\nAmplitud con el modelo exponencial: {A_exp(4.5):.5f}")

#Representa las cuatro estimaciones junto con los datos experimentales

fig, ax = plt.subplots()

ax.set_title("Comparacion estimaciones")
ax.set_xlabel("t")
ax.set_ylabel("A(t)")

ax.plot(t,A,color="red", label="Datos obtenidos")
ax.scatter(4.5,P_local(4.5), label="Lineal-Local")
ax.scatter(4.5,Pc_local(4.5), label="Cúbica-Local")
ax.scatter(4.5,p_mejor(4.5), label="Mejor polinomio global")
ax.scatter(4.5,A_exp(4.5), label="Modelo exponencial")

ax.set_xlim()
ax.set_xlim(4.48, 4.52)
ax.set_ylim(4.06, 4.17)
ax.grid()
ax.legend()


#4. Exprola la amplitud hasta t=20s utilizando el mejor ajuste polinómico y el modelo exponencial. Discute cual es físicamente más razonable

t_ext=np.linspace(0, 20.5,1000)

fig,ax=plt.subplots()

ax.set_title("Comparación de modelos en extrapolación")
ax.set_xlabel("t")
ax.set_ylabel("A(t)")

ax.scatter(t,A,color="orange", label="Experimental data")

ax.plot(t_ext,A_exp(t_ext), color="purple",label="Extrapolacion Exponencial")
ax.plot(t_ext,p_mejor(t_ext),color="cyan", label="Extrapolación Mejor polinomio global")

ax.grid()
ax.legend()

print(f"\nExtrapolación con modelo teórico: {A_exp(20):.5f} \nExtrapolación con polinomio global: {p_mejor(20):5f}")

#TEMA 5. DERIVACIÓN E INTEGRACIÓN

#5. Determina la velocidad de disminución de la amplitud en t=6s

#a) Sobre los datos experimentales mediantes diff centradas de orden 2 y 4

DA_2ce=f5.Derivada_datos(t, A, "2ce")
DA_4ce=f5.Derivada_datos(t, A, "4ce")
i=t[6:7]

print(f"\nVelocidad de disminución de A:\nDiferencias centrada ordén 2:{DA_2ce[6]:.5f}\nDiferencia centrada orden 4:{DA_4ce[6]:.5f}")

#b)Derivación analítica del modelo exponencial

def dA(t):
    return -gamma*A_0*np.exp(-gamma*t)

print(f"Derivada analítica:{dA(6):.5f}")

#c) Derivación analítica mejor polinomio

def dA_p(t):
    return 6*p_mejor.coef[0]*t**5 +5*p_mejor.coef[1]*t**4 +4*p_mejor.coef[2]*t**3 + 3*p_mejor.coef[3]*t**2 +2*p_mejor.coef[4]*t +p_mejor.coef[5]

print(f"Derivada analítica del polinomio{dA_p(6):.5f}")

#6. La energía mecánica des E=1/2K A(t)^2 con K=25, Calcula E inicial, E final y la P media disipada durante los primeros 12 segundos. Utilizando modelo exponencial

def E(t):
    return 0.5*25*A_exp(t)**2

print(f"\n\nLa energía inicial es E(t=0)={E(0):.5f}\nLa enerfia final es E(t=12)={E(12):.5f}")

def P_dis(t):
    return 0.5*25*2*A_exp(t)*A_0*(-gamma)*np.exp(-gamma*t)

print(f"\nLa potencia disipada estimada por el modelo exponencial ha sido: {-(P_dis(12)-P_dis(0))/12:.5f}")

#7. Calcula E mecanica media durante los primeros 12 segundos utilizando T, S13 y S38

#a) Datos experimentales
Em_T=1/12 * f5.Integral_Datos(t, 1/2*25*A**2, "T")
Em_S13=1/12 * f5.Integral_Datos(t, 1/2*25*A**2, "S13")
Em_S38=1/12 * f5.Integral_Datos(t, 1/2*25*A**2, "S38")

print(f"\nLa Energía Mecanica media sobre los datos experimentales es:\nTrapecios: {Em_T:.5f}\nSimpson 1/3: {Em_S13:.5f}\nSimpson 3/8: {Em_S38:.5f}")

#b) Modelo Exponencial ajustado con n=120

Em_expT= 1/12 * f5.Integral_Extendida(E, 0, 12, 120, "T")
Em_expS13= 1/12 * f5.Integral_Extendida(E, 0, 12, 120, "S13")
Em_expS38= 1/12 * f5.Integral_Extendida(E, 0, 12, 120, "S38")

print(f"\nLa Energía Mecanica media sobre el modelo exponencial es:\nTrapecios: {Em_expT:.5f}\nSimpson 1/3: {Em_expS13:.5f}\nSimpson 3/8: {Em_expS38:.5f}")

#8) Obtén analiticamente la energía mecánica medio y determina el error absoluto.

def SE_m (a,b):
    return -25*A_0**2/(4*gamma)*( (np.exp(-2*gamma*a))-(np.exp(-2*gamma*b)))

E_med=1/12 * SE_m(12, 0)

err_T=np.abs(E_med-Em_T)
err_S13=np.abs(E_med-Em_S13)
err_S38=np.abs(E_med-Em_S38)

print(f"\nEl error absoluto sobre las integrales experimentales son:\nTrapecios: {err_T:.5f}\nSimpson 1/3: {err_S13:.5f}\nSimpson 3/8: {err_S38:.5f}")

err_expT=np.abs(E_med-Em_expT)
err_expS13=np.abs(E_med-Em_expS13)
err_expS38=np.abs(E_med-Em_expS38)

print(f"\nEl error absoluto sobre las integrales del modelo teórico son:\nTrapecios: {err_expT:.5f}\nSimpson 1/3: {err_expS13:.5f}\nSimpson 3/8: {err_expS38:.5f}")

#9. Determina numericamente y analiticamente el instante en el que el oscilador a perdido el 90% de su Energía inicial

#Analiticamente

t_inst = np.log(10)/(2*gamma)

print(f"Analiticamente el tiempo estimado es: {t_inst:.8f}")
#Numericamente

def f(t):
    return E(t)/E(0) - 0.1

import FUNCIONES2_LCC as f2

I=f2.Buscar_Intervalos(f,0,12)

print(I)

t_instn,red,it,P=f2.Biseccion(f, 5,6, 300, 1e-6)

print(f"Númericamente el tiempo estimado es: {t_instn:.8f}")