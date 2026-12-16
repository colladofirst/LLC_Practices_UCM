import numpy as np
import matplotlib.pyplot as plt

#BUSCAR INTERVALOS DONDE SE CAMBIA EL SIGNO

def Buscar_Intervalos(f,a,b,n=1000):
    """
    Busca subintervalos con cambio de signo.
    """

    x = np.linspace(a,b,n+1)
    y = f(x)

    intervalos = []

    for i in range(n):

        if y[i] == 0:
            intervalos.append([x[i],x[i]])

        elif y[i]*y[i+1] < 0:
            intervalos.append([x[i],x[i+1]])

    if y[-1] == 0:
        intervalos.append([x[-1],x[-1]])

    return np.array(intervalos).reshape(-1,2)

"""
Posteriormente para calcular las raices en cada intervalo

intervalos = Buscar_Intervalos(f,0,10)

R = []

for a,b in intervalos:

    r,Er,it,P = Biseccion(f,a,b,100,1e-8)
    R.append(r)

print(R)

"""
#MÉTODO DE LA BISSECCIÓN

def Biseccion(f,a,b,nmax,tol):
    """
    Devuelve raíz, residuo, iteraciones
    e historial de aproximaciones.
    """

    if abs(f(a)) < tol:
        return a,abs(f(a)),0,np.array([a])

    if abs(f(b)) < tol:
        return b,abs(f(b)),0,np.array([b])

    if f(a)*f(b) > 0:
        raise ValueError("No hay cambio de signo")

    P = []
    c = (a+b)/2
    Er = abs(f(c))

    for i in range(nmax):

        c = (a+b)/2
        Er = abs(f(c))
        P.append(c)

        if Er < tol:
            return c,Er,i+1,np.array(P)

        if f(a)*f(c) < 0:
            b = c
        else:
            a = c

    return c,Er,nmax,np.array(P)

#MÉTODO DE NEWTON-RAPHSON

def Newton_Raphson(f,df,x0,nmax,tol):
    """
    Calcula una raíz mediante Newton-Raphson.

    Devuelve:
        x: raíz aproximada.
        Er: residuo absoluto |f(x)|.
        it: número de iteraciones.
        P: array con las aproximaciones sucesivas.
    """

    x = x0
    P = [x]
    Er = abs(f(x))

    if Er < tol:
        return x,Er,0,np.array(P)

    for i in range(nmax):

        if df(x) == 0:
            raise ValueError("Derivada nula")

        x = x-f(x)/df(x)

        P.append(x)
        Er = abs(f(x))

        if Er < tol:
            return x,Er,i+1,np.array(P)

    return x,Er,nmax,np.array(P)

"""
Si pidiesen representar la evolución en función de las iteraciones

r,Er,it,P = Newton_Raphson(f,df,x0,100,1e-6)

plt.plot(P,"o--")
plt.xlabel("Iteración")
plt.ylabel("Raíz aproximada")
plt.grid()

"""

#MÉTODO DEL PUNTO FIJO

def PuntoFijo(g,x0,nmax,tol,dg=None):

    P = [x0]
    G = []

    x = x0
    Er = abs(g(x)-x)

    if dg is not None:
        G.append(abs(dg(x)))

    if Er < tol:
        return x,Er,0,np.array(P),np.array(G)

    for i in range(nmax):

        x = g(x)
        P.append(x)

        if dg is not None:
            G.append(abs(dg(x)))

        Er = abs(g(x)-x)

        if Er < tol:
            return x,Er,i+1,np.array(P),np.array(G)

    return x,Er,nmax,np.array(P),np.array(G)

#MÉTODO REGULA FALSI

def RegulaFalsi(f,a,b,nmax,tol):

    if abs(f(a)) < tol:
        return a,abs(f(a)),0,np.array([a])

    if abs(f(b)) < tol:
        return b,abs(f(b)),0,np.array([b])

    if f(a)*f(b) > 0:
        raise ValueError("No hay cambio de signo")

    P = []
    x = a
    Er = abs(f(x))

    for i in range(nmax):

        if f(b) == f(a):
            raise ValueError("División por cero")

        x = (a*f(b)-b*f(a))/(f(b)-f(a))

        P.append(x)
        Er = abs(f(x))

        if Er < tol:
            return x,Er,i+1,np.array(P)

        if f(a)*f(x) < 0:
            b = x
        else:
            a = x

    return x,Er,nmax,np.array(P)


#MÉTODO DE LA SECANTE

def Secante(f,a,b,nmax,tol):

    P = [a,b]

    if abs(f(a)) < tol:
        return a,abs(f(a)),0,np.array([a])

    if abs(f(b)) < tol:
        return b,abs(f(b)),0,np.array(P)

    x = b
    Er = abs(f(x))

    for i in range(nmax):

        if f(a) == f(b):
            raise ValueError("División por cero")

        x = a-f(a)*(b-a)/(f(b)-f(a))

        P.append(x)
        Er = abs(f(x))

        if Er < tol:
            return x,Er,i+1,np.array(P)

        a = b
        b = x

    return x,Er,nmax,np.array(P)

#MÉTODO DE STEFFENSEN

def Steffensen(g,x0,nmax,tol):

    P = [x0]
    x = x0
    Er = abs(g(x)-x)

    if Er < tol:
        return x,Er,0,np.array(P)

    for i in range(nmax):

        x1 = g(x0)
        x2 = g(x1)

        denominador = x2-2*x1+x0

        if abs(denominador) < 1e-14:
            raise ValueError("Denominador demasiado pequeño")

        x = x0-(x1-x0)**2/denominador

        P.append(x)
        Er = abs(g(x)-x)

        if Er < tol:
            return x,Er,i+1,np.array(P)

        x0 = x

    return x,Er,nmax,np.array(P)

#FUNCIÓN DE ANALSIS CONVERGENCIA MÉTODOS

def Plot_Convergencia(f,Metodos,Historiales,r_exacta=None):

    n = 2 if r_exacta is None else 3

    fig,ax = plt.subplots(1,n,figsize=(5*n,5))

    for i in range(len(Metodos)):

        P = np.array(Historiales[i])
        k = np.arange(len(P))

        # Evolución de las aproximaciones
        ax[0].plot(k,P,"o-",label=Metodos[i])

        # Residuo absoluto
        R = np.abs(f(P))
        mask = R > 0

        ax[1].semilogy(k[mask],R[mask],"o-",
                       label=Metodos[i])

        # Error absoluto
        if r_exacta is not None:

            E = np.abs(P-r_exacta)
            mask = E > 0

            ax[2].semilogy(k[mask],E[mask],"o-",
                           label=Metodos[i])

    ax[0].set_title("Aproximaciones sucesivas")
    ax[0].set_ylabel("x")

    ax[1].set_title("Residuo absoluto")
    ax[1].set_ylabel("|f(x)|")

    if r_exacta is not None:

        ax[0].axhline(r_exacta,color="black",
                      linestyle="--")

        ax[2].set_title("Error absoluto")
        ax[2].set_ylabel("|x-r|")

    for eje in ax:

        eje.set_xlabel("Índice de aproximación")
        eje.legend()
        eje.grid()

    plt.tight_layout()
    plt.show()
"""
Ej de uso

Comparacion todos los metodos

Metodos = ["Bisección","Newton","Punto fijo",
           "Regula Falsi","Secante","Steffensen"]

Historiales = [P_B,P_N,P_P,P_R,P_S,P_ST]

Plot_Convergencia(f,Metodos,Historiales,r_exacta)

Comparacion Newton y Biseccion

Metodos = ["Newton","Bisección"]

Historiales = [P_N,P_B]

Plot_Convergencia(f,Metodos,Historiales)

"""
"""
#MUY UTIL:
    ax.axhline(0, color="black") #Dibuja linea recta en x=0, sirve para ver bien las raíces
    
#1. PRECISIÓN DE MÁQUINA:
-El ordenador guarda los números con cantidad finita de cifras. Llega un punto donde la corrección es tan pequeña que el resultado almacenado NO cambia

#np.spacing(x) = indica la separación hacia el número representable, es decir el salto que hay desde x al siguiente número real
#Ex=np.spacing(1.0) -->2.220446049250313e-16 --> 1.0 + np.spacing(1.0) = 1.0000000000000002
#Para un x negativo, np.spacing (x) devuelve un número negativo, por lo que se usa abs(np.spacing(x)) cuando sólo queremos el tamaño de separación positivo

#2. BISECCIÓN HASTA PRECISIÓN MÁX:
-Cada iteración divide la anchura entre 2, si inicialmente L=b-a, tras n reducciones L=(b-a)/2^n. Para una anchura como máximo δ: L/2^n <= δ --> n>=log_2(L/δ)

-Se debe redondear hacia arriba, en un intervalo de L=1 para dejarlo por debajo de 1e-3 necesitas 10 reducciones (2e-10\approx0.000977)

-Con esto CONTROLAS ANCHURA DEL INTERVALO, NO EL RESIDUO. El error |f(c)| en la raíz es como máximo la mitad de la anchura

#3. fsolve

Es una función de SciPy (from scypy.optimize import fsolve).

def f(x):
    return x**2-2

sol= fsolve(f,1.5) #El 1.5 es una aprox inicial
raiz=sol[0]

-Devuelve un array incluso para 1 sóla incógnita. El punto inicial dado influye en que raíz encuentra y no garantiza su convergencia. fsolve también permite resolver sist. ec. NO lineales

#POLINOMIOS con Polynomial:
-Es una función de numpy (from numpy.polinomial import Polynomial)

p= Polynomial([-6,11,-6,1]) #Aquí debes escribir los coeficientes de MENOR A MAYOR GRADO. Si falta alguna potencia pon un 0.

-p(2) #Evalua el polinomio
-p.roots() #Todas sus raíces (1,2,3)
-dp=p.deriv() #Polinomio derivado
-q= Polynomial.fromroots([1,2,3]) #Construye un polinomio con esas raices

"""