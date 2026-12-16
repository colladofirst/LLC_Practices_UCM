import numpy as np
import matplotlib.pyplot as plt
import scipy.linalg as scipy


#1. 

#a) Representar graficamente los 5 pares de datos

T=np.array([8.8,7.2,6.0,4.2,2.8])
x=np.array([0.5,1.0,2.0,3.0,4.0])

fig, ax=plt.subplots()

for i in range (T.shape[0]):
    ax.scatter(x[i],T[i]).set_color("orange")
    
ax.set_title("Representación gráfica de datos")
ax.set_xlabel("x (m)")
ax.set_ylabel("T (ºC) ")


#b) Calcula el polinomio de interpolación de grado 4. Emplea np.vander

#PARA CREAR UN POLINOMIO DE INTERPOLACION

#Creamos Matriz de Vandermonde

V=np.vander(x)

#Resolvemos el sist. V@coef= T

coef=np.linalg.solve(V,T)

for i in range(coef.shape[0]):
    print("\n",coef[i])
    
#Ahora definimos el polinomio

def P(x):
    return np.polyval(coef,x)

#c) Estimar la TºC en x=1.5 y x=2.5 de acuerdo con el polinomio

print("\n",P(1.5))
print("\n",P(2.5))

#d) Superponer en la gráfica del a) el trazo del Polinomio dentro del rango de [0,4.5] en color azul y los puntos de x=1.5, x=2.5m con estrellas verdes


X=np.linspace(0,4.5,1000)

ax.plot(X,P(X), color="blue")
ax.scatter(1.5,P(1.5),marker="*").set_color("green")
ax.scatter(2.5,P(2.5),marker="*").set_color("green")

#e) Comprobar el resultado de c) con el obtenido mediante las funciones de interp1d y cubicSpline de scipy.interpolate

from scipy.interpolate import interp1d

f=interp1d(x,T,kind="linear")

print("\n", f([1.5,2.5]))


from scipy.interpolate import CubicSpline

f = CubicSpline(x, T, bc_type="natural")
print("\n", f([1.5, 2.5]))

#f) La función np.polyfit ajsute pares de datos por mín cuadrados, devolviendo un array con los coefs del polinómio el cual se puede evaluar conj np.polyval

coeficientes = np.polyfit(x, T, len(x) - 1)

temperaturas = np.polyval(coeficientes, [1.5, 2.5])

print("\n", temperaturas)


#2. 

#a) Genera polinomios de ajustes de grado 1,2,3,4 y 5 mediante polyfit de numpy. Determina el residuo para cada punto x observado, la norma de los residuos y el error cuadrático medio.
#Residuo en cada punto xi: Ri=(fi-Pn(xi)), Norma de los residuos NR=sqrt(sum^n_i=1 Ri^2), Error cuadrático medio: ECM=NR/sqrt(m)
#Representa gráficamente la distribución de los residuos de cada ajuste. Basándote en esta gráfica y en las métricas ¿qué ajuste eliges?

x=np.array([4,4.5,5,5.5,6,6.5,7,7.5], dtype=float)
f=np.array([2.2,3.5,4,6,6.5,7.3,8.2,8.7], dtype=float)

fig, ax=plt.subplots()

for i in range(1,6):
    c=np.polyfit(x,f,i)
    P=np.poly1d(c)
    
    R=f-P(x)
    NR=np.linalg.norm(R)
    ECM=NR/np.sqrt(len(x))
    
    print(f"Grado {i}: NR = {NR: .4f}, ECM = {ECM: .4f}")
    ax.plot(x,R,"o-", label=f"Grado {i}")
    
ax.axhline(0,color="black", linestyle="--")
ax.set_xlabel("x")
ax.set_ylabel("Residuo")
ax.legend()
plt.show()

#b) Dibuja una gráfica con los polinomios de ajuste de grado 2,3 y 4 para los valores de x entre 3 y 8.

X=np.linspace(4,7.5,1000)

fig, ax=plt.subplots()

for grado in range(2,5):
    c=np.polyfit(x,f,grado)
    P=np.poly1d(c)
    
    ax.plot(X,P(X), label=f"P(x) grado {grado}")

for i in range (x.shape[0]):
    ax.scatter(x[i],f[i],color="red", marker="*")
ax.set_title("Polinomios")
ax.set_xlabel("x")
ax.set_ylabel("P(x)")


#c) Qué observas si añades el polinomio de grado máx?

c=np.polyfit(x,f,x.shape[0]-1)
P=np.poly1d(c)

ax.plot(X,P(X),label="P(x) grado 7")
ax.legend()

plt.show()



#3. Abre fichero datos.txt con np.loadtxt

#a) Representa la  2º columna de datos (y) del fichero frente a la 1º columan datos (x)
#Obtén la recta de regresión lineal y los polinómios de mínimos cuadradados de grados 2,3 y 4
#Cual es mejor ajuste según la distribución de residuos?


datos=np.loadtxt("datos.txt")

x=datos[:,1]
y=datos[:,0]

fig, ax= plt.subplots()

ax.set_title("Ajustes polinómicos")
ax.set_xlabel("x")
ax.set_ylabel("y")

ax.scatter(x,y,label="Datos originales")

for grado in range(2,5):
    c=np.polyfit(x,y,grado)
    P=np.poly1d(c)
    
    ax.plot(x,P(x), label =f"Ajuste con P(x) grado {grado}")

ax.grid()
ax.legend()
plt.show()

fig, ax =plt.subplots()

for grado in range (2,5):
    c=np.polyfit(x,y,grado)
    P=np.poly1d(c)
    
    R=y-P(x)
    
    ax.scatter(x,R,label=f"Residuos grado {grado}")
    print(f"Grado {grado}: NR = {np.linalg.norm(R):.6f}")
    

ax.axhline(0, color="red", linestyle="--")
ax.legend()
plt.show()
    

#Repite los calculos anteriores usando la la 1º columna como x, y la 3º como y


x=datos[:,0]
y=datos[:,2]

fig, ax= plt.subplots()

ax.set_title("Ajustes polinómicos")
ax.set_xlabel("x")
ax.set_ylabel("y")

ax.scatter(x,y,label="Datos originales")

for grado in range(2,5):
    c=np.polyfit(x,y,grado)
    P=np.poly1d(c)
    
    ax.plot(x,P(x), label =f"Ajuste con P(x) grado {grado}")

ax.grid()
ax.legend()
plt.show()

fig, ax =plt.subplots(1,3, figsize=(15,4))

for grado in range (2,5):
    c=np.polyfit(x,y,grado)
    P=np.poly1d(c)
    
    R=y-P(x)
    
    ax[grado-2].scatter(x, R, s=12)
    ax[grado-2].axhline(0, color="red", linestyle="--")
    ax[grado-2].set_title(f"Residuos grado {grado}")
    ax[grado-2].set_xlabel("x")
    ax[grado-2].set_ylabel("Residuo")

    print(f"Grado {grado}: NR = {np.linalg.norm(R):.6f}")
    

plt.tight_layout()
plt.show()




#4. CALCULO DE PERMEABILIDAD MAGNÉTICA

#Obten los datos del fichero practicaB.txt. 1º columna I, 2º columna B.
#B=\mu_0 I/(2a), donde a= R espira, calcula  mu a partir del ajuste lineal de los datos

datos=np.loadtxt("practicaB.txt")

I=datos[:,0]
B=datos[:,1]

c=np.polyfit(I,B,1)
P=np.poly1d(c)

fig, ax= plt.subplots()

x=np.linspace(I[0]-1,I[I.shape[0]-1]+1,1000)

ax.text(0.75, 1, f"y = {c[0]:.3f}x + {c[1]:.3f}") #Con esto introducimos la eq de la recta
ax.scatter(I,B,label="Experimental data", color="orange")
ax.plot(x,P(x),label="Ajuste lineal")

ax.grid()
ax.legend()
ax.set_title("Representación lineal de campo magnético B \n frente a la corriente")
ax.set_xlabel("I (A)")
ax.set_ylabel("B (T)")

plt.show()

#AL USAR POLYFIT LOS DATOS ESTÁN GUARDADOS EN LOS COEFICIENTES DEL POLINOMIO

#c[0]=m
#c[1]=b

mu_0=2*(0.000001)*c[0]

print(mu_0)



#5. ENFRIAMIENTO DE UN CUERPO

#a) El fichero relaja.npz tiene los datos de un enfriamiento de un cuerpo
#t = tiempo, T= temperatura y Ta= Temperatura ambiente

#Ajusta los datos originales con P_4 y representa polinomio junto a los datos

#Como extraemos datos de un .npz

datos=np.load("relajaT.npz")

t = datos["t"]
T = datos["T"]
Ta = datos["Ta"]

c=np.polyfit(t,T,4)
P=np.poly1d(c)

fig, ax=plt.subplots()

ax.set_title("Representación de la temperatura frente al tiempo")
ax.set_xlabel("t (s)")
ax.set_ylabel("T (ºC)")

ax.scatter(t,T,label="Experimental data",color="orange")
x=np.linspace(t[0], t[t.shape[0]-1],1000)
ax.plot(x,P(x),label="Ajuste con $P_4(x)$")
ax.legend()
ax.grid()

plt.show()

#Obten por el método de Vandermonde el P interpolación y representalo junto a los datos
#¿Ocurre algo inesperado?
import scipy as sc

#MÉTODO VANDERMODE


V=np.vander(t)

c=sc.linalg.solve(V,T)

P=np.polyval(c,t)

fig, ax =plt.subplots()

ax.set_title("Representación de la temperatura frente al tiempo")
ax.set_xlabel("t (h)")
ax.set_ylabel("T (ºC)")

ax.scatter(t,T,label="Experimental data",color="orange")
x=np.linspace(t[0], t[t.shape[0]-1],1000)
ax.plot(x,P(x),label="Ajuste con P(x) interpolacion", color="green")
ax.legend()
ax.grid()



#c) Extrae los pares de puntos para t=0,10,30,60,100h. Haya P interpolación que pasa x esos pares y representalo junto a los datos
#¿Sirve para interpolar estos datos t=[0,100]?
t_new=np.array([0,10,30,60,100])
T_new=[]
for i in range(t_new.shape[0]):
    T_new.append(T[t_new[i]])
    
T_new=np.asarray(T_new,dtype=float)

c=np.polyfit(t_new,T_new,t_new.shape[0]-1)
P_new=np.poly1d(c)

fig, ax=plt.subplots()

ax.scatter(t,T,label="Experimental Data", color="orange")
x=np.linspace(0,100,1000)
ax.plot(x,P_new(x),label="$P_5(x)$ interpolacion")
ax.set_title("Representación de la temperatura frente al tiempo")
ax.set_xlabel("t (h)")
ax.set_ylabel("T (ºC)")
ax.legend()
ax.grid()
plt.show()

#d) Se quiere aumentar la resolución de las muestras sintéticas cada 0.1h.
#Representar en la grafica la interpolación con resolucion de 0.1h por los métodos:
#1. Orden cero, 2.lineal, 3. Splines cúbicos. Haz zoom para ver las diferencias


from scipy.interpolate import interp1d, CubicSpline

t_new = np.linspace(0, 100, 1001)

P0 = interp1d(t, T, kind="previous")
P1 = interp1d(t, T, kind="linear")
P3 = CubicSpline(t, T)

fig, ax = plt.subplots(1,3)

ax[0].scatter(t, T, color="orange", s=10, label="Experimental Data")
ax[1].scatter(t, T, color="orange", s=10, label="Experimental Data")
ax[2].scatter(t, T, color="orange", s=10, label="Experimental Data")

ax[0].plot(t_new, P0(t_new), label="Orden cero")
ax[1].plot(t_new, P1(t_new), label="Lineal")
ax[2].plot(t_new, P3(t_new), label="Spline cúbico")

ax[0].set_xlabel("t (h)")
ax[0].set_ylabel("T (ºC)")
ax[0].set_title("Método orden cero")
ax[0].legend()
ax[0].grid()


ax[1].set_xlabel("t (h)")
ax[1].set_ylabel("T (ºC)")
ax[1].set_title("Método lineal")
ax[1].legend()
ax[1].grid()


ax[2].set_xlabel("t (h)")
ax[2].set_ylabel("T (ºC)")
ax[2].set_title("Método Splines Cúbicos")
ax[2].legend()
ax[2].grid()


ax[0].set_xlim(40, 45)
ax[0].set_ylim(12, 16)
ax[1].set_xlim(40, 45)
ax[1].set_ylim(12, 16)
ax[2].set_xlim(40, 45)
ax[2].set_ylim(12, 16)

plt.show()

#e) Representar extrapolación en el intervalo t=101:120h. Utilizando polinomios de ajutes e interpolación
#¿Sirven los módelos para ajustar la T?

t_extra=np.arange(101,120,1)

fig, ax= plt.subplots()

#Datos experimentales

ax.scatter(t,T, color="orange", label ="Experimental data")

ax.plot(t_extra,P(t_extra),label = "Extrapolacion ajuste P4")

ax.plot(t_extra,P_new(t_extra), label = "Extrapolación interpolacion P4")

ax.axhline(Ta, label="Temperatura ambiente", linestyle="--", color="red")

ax.legend()
ax.grid()

ax.set_title("Ajuste de datos e Interpolación")
ax.set_xlabel("t (h)")
ax.set_ylabel("TºC")

#f) Representa gráficamente los datos [t,Log(abs(T-Ta))]. Comprobar si hay una relación lineal

t_log=t.copy()

T_log=np.log(np.abs(T-Ta))

fig, ax=plt.subplots()

ax.plot(t_log,T_log,label="Representación log(T-Ta) frente a t")

ax.set_title("Ajuste de $\ln(|T-T_a|)$ frente a t")
ax.set_xlabel("t (h)")
ax.set_ylabel("$\ln(|T-T_a|)$ ")

ax.set_xlim(0, 40)
ax.set_ylim(0.5, 3)

plt.show()

#g) Ajustar los datos útiles por una recta en el espacio [[t,Log(abs(T-Ta))]]

t_util=t_log[(t_log>=0) & (t_log<=40)]
T_util=T_log[(t_log>=0) & (t_log<=40)]

c=np.polyfit(t_util,T_util,1)
P_log=np.poly1d(c)

fig,ax=plt.subplots()

ax.plot(t_log,T_log,label="Representación log(T-Ta) frente a t")
ax.plot(t_util,P_log(t_util), label="Ajuste lineal")

ax.set_title("Ajuste de $\ln(|T-T_a|)$ frente a t")
ax.set_xlabel("t (h)")
ax.set_ylabel("$\ln(|T-T_a|)$ ")

ax.set_xlim(0, 40)
ax.set_ylim(0.5, 3)
ax.grid()
ax.legend()
plt.show()

#h) Relacionar la recta de ajuste con la ec y sacar el valor de las cte.

k1=np.exp(c[1])
k2=-c[0]

print(f"Los valores de las constatnes son: \nk1={k1: .3f} \nk2={k2: .3f}")

#i) Representar los datos y el model eq1 en el rango t[0:1:120]

t_modelo = np.arange(0, 121, 1)

T_modelo = Ta + k1*np.exp(-k2*t_modelo)

fig, ax = plt.subplots()

ax.scatter(t, T, color="orange", s=10,
           label="Datos experimentales")

ax.plot(t_modelo, T_modelo,
        label="Modelo exponencial")

ax.axhline(Ta, color="red", linestyle="--",
           label="Temperatura ambiente")

ax.set_title("Modelo de enfriamiento de Newton")
ax.set_xlabel("t (h)")
ax.set_ylabel("T (ºC)")

ax.legend()
ax.grid()
plt.show()

#j) Calcula la desviación estandar de los datos frente al modelo. Representa los datos, el model y margén de confianza (3sigmas)

Tm= Ta+k1*np.exp(-k2*t)

R=T-Tm

sigma=np.sqrt(np.sum(R**2)/(len(T)-1))

print(f"Sigma = {sigma:.4f} ºC")

fig, ax=plt.subplots()

ax.scatter(t,T, color="orange", label = "Experimental data")

ax.plot(t_modelo, T_modelo, label="Modelo exponencial")

ax.fill_between(t_modelo,T_modelo-3*sigma, T_modelo+3*sigma, alpha=0.4, label=r"$\pm 3\sigma$", color="green")

ax.axhline(Ta,color="red", linestyle="--", label=r"$T_a$")

ax.set_title("Modelo exponencial y margen de confianza")
ax.set_xlabel("t (h)")
ax.set_ylabel("T (ºC)")
ax.legend()
ax.grid()

plt.show()
