import numpy as np
import matplotlib.pyplot as plt
import FUNCIONES4_LCC as f4
import FUNCIONES5_LCC as f5

def f(x):
    return 1/(1+25*x**2)

#T.4 INTERPOLACION Y CONDICIONAMIENTO

#1. CREA 3 CONJ DE 5,11 Y 21 NODOS

x1=np.arange(-1,1+2/5,2/5)
x2=np.arange(-1,1+2/11,2/11)
x3=np.arange(-1,1+2/21,2/21,)

y1=f(x1)
y2=f(x2)
y3=f(x3)

#2. Construye polinomio interpolador de cada conj. con Vandermonde

V1=np.vander(x1)
V2=np.vander(x2)
V3=np.vander(x3)

c1=np.linalg.solve(V1,y1)
c2=np.linalg.solve(V2,y2)
c3=np.linalg.solve(V3,y3)

P1=np.poly1d(c1)
P2=np.poly1d(c2)
P3=np.poly1d(c3)

#3.Representa los 3 polinomios junto con la función original

X=np.linspace(-1, 1,1000,True)
F=f(X)

fig, ax=plt.subplots()

ax.set_title("Comparación función y polinomios interpoladores")
ax.set_xlabel("x")
ax.set_ylabel("f(x)")

ax.plot(X,F,label="funcion original",color="red")
ax.plot(X,P1(X),label="Polinomio de 5 nodos", color="purple")
ax.plot(X,P2(X),label="Polinomio de 11 nodos", color="blue")
ax.plot(X,P3(X),label="Polinomio de 21 nodos", color="orange")

ax.scatter(x1,y1,color="purple")
ax.scatter(x2,y2,color="blue")
ax.scatter(x3,y3,color="orange")

ax.grid()
ax.legend(handlelength=1.3,borderpad=0.5)

#4. Calcula el número de condicion de cada matriz de vandermonde

k1=np.linalg.cond(V1)
k2=np.linalg.cond(V2)
k3=np.linalg.cond(V3)

#5. Calcula el RMSE de cada intepolador sobre malla independiente de 1000 puntos. ¿Aumentar el grado mejora la interpolación?

R1=F-P1(X)
R2=F-P2(X)
R3=F-P3(X)

rmse1=np.sqrt(np.mean(R1**2))
rmse2=np.sqrt(np.mean(R2**2))
rmse3=np.sqrt(np.mean(R3**2))

fig, ax=plt.subplots()

ax.set_title("Comparación de RMSE")
ax.set_ylabel("RMSE")
ax.set_xlabel("Nodos")

ax.scatter(5,rmse1,label="5 nodos")
ax.scatter(11,rmse2,label="11 nodos")
ax.scatter(21,rmse3,label="21 nodos")

ax.grid()
ax.legend()

min_rmse=min(rmse1,rmse2,rmse3)

if(min_rmse==rmse1):
    grado=5
elif(min_rmse==rmse2):
    grado=11
else:
    grado=21
    
print (f"El polinomio con menor RMSE es el de {grado} nodos con RMSE= {min_rmse:.5f}")

"""
El polinomio con menor RMSE el de 5 nodos. El grado no mejora la interpolación puesto que la matriz de Vandermonde
puedo venir peor condicionada afectando así a los cálculos
"""

#6. Calcula analiticamente f'

def df(x):
    return -50*x/(1+25*x**2)**2

#7. Aproxima f'(0.3) mediante los métodos 2ad,2ce,3ad y 4ce. utilizando:
    
h=np.logspace(-16,-1,100)

df_2ad=f5.Derivada(f, 0.3, h, "2ad")
df_2ce=f5.Derivada(f, 0.3, h, "2ce")
df_3ad=f5.Derivada(f, 0.3, h, "3ad")
df_4ce=f5.Derivada(f, 0.3, h, "4ce")


#8. Representa los errores en escala log, determina orden de precisión exp y encuentra paso optimo en cada método.


err_2ad = np.abs(df(0.3)-df_2ad)
err_2ce = np.abs(df(0.3)-df_2ce)
err_3ad = np.abs(df(0.3)-df_3ad)
err_4ce = np.abs(df(0.3)-df_4ce)

fig, ax = plt.subplots()

ax.loglog(h,err_2ad,label="2ad")
ax.loglog(h,err_2ce,label="2ce")
ax.loglog(h,err_3ad,label="3ad")
ax.loglog(h,err_4ce,label="4ce")

ax.set_xlabel("h")
ax.set_ylabel("Error absoluto")
ax.grid()
ax.legend()

P=f5.Plot_Orden_Precision(f, 0.3, h, df(0.3))


mask = (h >= 1e-3) & (h <= 1e-2)

p_2ad = np.polyfit(np.log(h[mask]),np.log(err_2ad[mask]),1)[0]
p_2ce = np.polyfit(np.log(h[mask]),np.log(err_2ce[mask]),1)[0]
p_3ad = np.polyfit(np.log(h[mask]),np.log(err_3ad[mask]),1)[0]
p_4ce = np.polyfit(np.log(h[mask]),np.log(err_4ce[mask]),1)[0]

print(p_2ad,p_2ce,p_3ad,p_4ce)



#9. Calcula analiticamente \int f(x) dx entre 1 y -1

I_analitica=1/5 * np.arctan(5*1) - 1/5 * np.arctan(5*-1)

print(f"El valor de la integral analítica es: {I_analitica: .7f}")

#10. Determina el menor número de subintervalos necesarios para que el error abs de cada método de integración sea <10e-6

n_T=1
n_S13=2
n_S38=3 

i_T=0
i_S13=0
i_S38=0

todos=False

I_T=f5.Integral_Extendida(f, -1, 1, n_T, "T")
I_S13=f5.Integral_Extendida(f, -1, 1, n_S13, "S13")
I_S38=f5.Integral_Extendida(f, -1, 1, n_S38, "S38")

err_T=np.abs((I_analitica-I_T))
err_S13=np.abs(I_analitica-I_S13)
err_S38=np.abs(I_analitica-I_S38)

while (todos==False and n_T+n_S13+n_S38<5000):
    
    if(err_T<=1e-6 and err_S13<=1e-6 and err_S38<=1e-6):
        todos=True
    else:
        
        I_T=f5.Integral_Extendida(f, -1, 1, n_T+1, "T")
        I_S13=f5.Integral_Extendida(f, -1, 1, n_S13+2, "S13")
        I_S38=f5.Integral_Extendida(f, -1, 1, n_S38+3, "S38")
        
        err_T=np.abs((I_analitica-I_T))
        err_S13=np.abs((I_analitica-I_S13))
        err_S38=np.abs((I_analitica-I_S38))
        
        
        if(err_T<=1e-6 and i_T==0):
            n_Tmin=n_T+1
            i_T=1
        
        if(err_S13<=1e-6 and i_S13==0):
            n_S13min=n_S13+2
            i_S13=1
            
        if(err_S38<=1e-6 and i_S38==0):
            n_S38min=n_S38+3
            i_S38=1
        
        n_T=1+n_T
        n_S13=2+n_S13
        n_S38=3+n_S38

print(f"SUBINTERVALOS NECESARIOS PARA CADA MÉTODO:\n-Trapecios:{n_Tmin}\n-Simpson 1/3:{n_S13min}\n-Simpson 3/8:{n_S38min}")


    