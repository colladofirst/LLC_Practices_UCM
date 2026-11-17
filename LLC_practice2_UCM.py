import numpy as np
import matplotlib.pyplot as plt
from scipy.optimize import root_scalar


"""
# 1. Función cuya gráfica y raíces se estudian en el ejercicio 1.
def f(x):
    return np.exp(np.sin(x)) - 2*np.cos(x)

#b) Dibujar la función

x=np.linspace(0,10,1000)

fig, ax=plt.subplots()

ax.plot(x,f(x),label="f(x)")

ax.axhline(0, color="black", linestyle="-") #Linea horizontal y=0
ax.set_xlabel("x")
ax.set_ylabel("f(x)")
ax.grid()
ax.legend()

plt.show()

#C) Calcular raices con root_scalar 

r1=root_scalar(f,bracket=[0,2], method= "bisect")
print(r1.root)

r2=root_scalar(f,bracket=[4,6], method= "bisect")
print(r2.root)

r3=root_scalar(f,bracket=[6,8], method= "bisect")
print(r3.root)

# OTROS MÉTODOS PARA root_scalar son:
    #"newton"
    #"secant"
    #"brentq"

#ROOT_SCALAR devuelve OBJETO con información sobre caluclo:
    #sol.root = raíz aprox
    #sol.converged = si el metodo ha convergido
    #sol.iterations = las iteraciones que ha empleado el método
    #sol.function_callas = número de evaluaciones de f
    #sol.flag = Motivo de finalización
    #sol.method = método utilizado
"""
# 2. MÉTODO DE LA BISECCIÓN

def Biseccion(f, a, b, nmax, tol):

    # Si los extremos tienen el mismo signo, no se garantiza
    # la existencia de una raíz mediante el cambio de signo.
    
    if f(a)*f(b) > 0:
        raise ValueError(f"No hay cambio de signo en [{a}, {b}]")
        
    #Comprobamos que los extremos no sean raíces:
        
    if (np.abs(f(a))<tol):
        return a, np.abs (f(a)), 0
    
    if (np.abs(f(b))<tol):
        return b, np.abs (f(b)), 0
    
    for i in range(nmax):

        # Calculamos el punto medio del intervalo.
        c = (a+b)/2

        # Terminamos si el residuo |f(c)| es menor que la tolerancia.
        if np.abs(f(c)) < tol:
            return c, np.abs(f(c)), i+1

        # Conservamos la mitad del intervalo donde hay cambio de signo.
        if f(a)*f(c) < 0:
            b = c
        else:
            a = c

    # Si agotamos las iteraciones, devolvemos la última aproximación.
    return c, np.abs(f(c)), nmax

"""
# Función de prueba para los métodos numéricos.
def g(x):
    return np.exp(x) - x**2


raiz, error, n = Biseccion(g, -1, 0, 100, 1e-6)

print("Raíz:", raiz)
print("Error:", error)
print("Iteraciones:", n)


# 3. MÉTODO DE NEWTON-RAPHSON

# Derivada de la función de prueba.
def dg(x):
    return np.exp(x) - 2*x
"""

def Newton_Rapshon(f, df, x0, nmax, tol):

    for i in range(nmax):
        
        if (df(x0)==0):
            raise ValueError(f"Derivada en {x0} = 0")
        # Calculamos la siguiente aproximación mediante la fórmula de Newton.
        x_1 = x0 - f(x0)/df(x0)

        # Actualizamos el punto para la siguiente iteración.
        x0 = x_1

        # Terminamos si el residuo es menor que la tolerancia.
        if np.abs(f(x_1)) < tol:
            return x_1, np.abs(f(x_1)), i+1

    return x_1, np.abs(f(x_1)), nmax

"""
raiz, error, n = Newton_Rapshon(g, dg, 0, 100, 1e-6)

print("Raíz:", raiz)
print("Error:", error)
print("Iteraciones:", n)


# 4. MÉTODO DEL PUNTO FIJO

# Primera reorganización de e^x - x^2 = 0.
# Solo está definida para x > 0.
def h1(x):
    return 2*np.log(x)


# Segunda reorganización, correspondiente a la raíz negativa.
def h2(x):
    return -np.sqrt(np.exp(x))

"""
def PuntoFijo(g, dg, x0, nmax, tol):

    valores = [x0]
    mod_dg = [np.abs(dg(x0))]

    if mod_dg[0] >= 1:
        print(f"Cuidado, |g'({x0})| >= 1")

    Er = np.abs(g(x0) - x0)

    if Er < tol:
        return x0, Er, 0, valores, mod_dg

    for i in range(nmax):

        x = g(x0)

        valores.append(x)
        mod_dg.append(np.abs(dg(x)))

        if mod_dg[-1] >= 1:
            print(f"Cuidado, |g'({x})| >= 1")

        Er = np.abs(g(x) - x)

        if Er < tol:
            return x, Er, i+1, valores, mod_dg

        x0 = x

    return x, Er, nmax, valores, mod_dg

"""
raiz1, error1, n1 = PuntoFijo(h1, 1, 100, 1e-6) #PROBLEMA EN PUNTO INICIAL x_0--> ln|0|
raiz2, error2, n2 = PuntoFijo(h2, 1, 100, 1e-6)


# 5. APROXIMACIÓN DE PI MEDIANTE NEWTON-RAPHSON

# Funciones que tienen una raíz en x = pi.
def y1(x):
    return np.cos(x) + 1


def y2(x):
    return np.cos(x/2)


# Derivadas de las dos funciones.
def dy1(x):
    return -np.sin(x)


def dy2(x):
    return -0.5*np.sin(x/2)

"""
def Newton_R(f, df, x0, nmax, tol):

    x = x0

    # Guardamos el punto inicial y después cada aproximación,
    # junto con el valor de la función, para representarlos.
    P = [(x, f(x))]

    for i in range(nmax):
        if (df(x)==0):
            raise ValueError(f"Derivada en {x} = 0")
        x1 = x - f(x)/df(x)
        P.append((x1, f(x1)))

        # Aquí usamos como criterio de parada la diferencia
        # entre dos aproximaciones consecutivas.
        if np.abs(x1-x) < tol:
            return x1, P, i+1

        x = x1

    return x, P, nmax

"""
# a) Representamos las funciones y sus derivadas.
x = np.linspace(np.pi/2, 3*np.pi/2, 100)

fig, ax = plt.subplots()

ax.set_xlabel("x")
ax.set_ylabel("y")

ax.plot(x, y1(x), label="$y_1$")
ax.plot(x, y2(x), label="$y_2$")
ax.plot(x, dy1(x), label="$y_1'$")
ax.plot(x, dy2(x), label="$y_2'$")


# b) Aplicamos Newton desde x0 = 3, con tolerancia 0.001.
r1, P1, n1 = Newton_R(y1, dy1, 3, 100, 0.001)
r2, P2, n2 = Newton_R(y2, dy2, 3, 100, 0.001)

# Añadimos a la gráfica los puntos obtenidos en las iteraciones.
for xi, yi in P1:
    ax.scatter(xi, yi, color="blue")

for xi, yi in P2:
    ax.scatter(xi, yi, color="orange")

ax.legend()
ax.grid()
plt.show()

# c) Mostramos las iteraciones para comparar la convergencia.
print("Iteraciones para y1:", n1)
print("Iteraciones para y2:", n2)


# 6. DISTRIBUCIÓN DE MAXWELL

def f(v, m, T):

    # Constante de Boltzmann, en J/K.
    k = 1.380649e-23

    # Densidad de probabilidad de la rapidez v para una
    # partícula de masa m en un gas a temperatura T.
    return (
        np.sqrt(2/np.pi)
        * (m/(k*T))**(3/2)
        * v**2
        * np.exp(-m*v**2/(2*k*T))
    )


# a) Evaluamos la distribución del nitrógeno a 300 K.
v = np.linspace(0, 1500, 100)
N2 = f(v, 4.65e-26, 300)


# b) Buscamos el máximo entre los valores calculados.
x0 = N2[0]
x_max = 0

for i in range(len(N2)):

    # Si encontramos un valor mayor, guardamos su valor y su índice.
    if x0 < N2[i]:
        x_max = i
        x0 = N2[i]

# Obtenemos la rapidez correspondiente al máximo de la distribución.
v_max = v[x_max]

print(f"Velocidad más probable: {v_max:.2f} m/s")


# c) Buscamos la temperatura para la que f(v_max, m, T) = 0.001.
def g(T):

    # Mantenemos fija la velocidad obtenida a 300 K.
    # Restamos 0.001 para transformar la condición en g(T) = 0.
    return f(v_max, 4.65e-26, T) - 0.001


# Buscamos la raíz por debajo de 300 K, ya que debemos enfriar el gas.
sol = root_scalar(g, bracket=[1, 300])
T_nueva = sol.root

print(f"Deberemos bajar la temperatura {300-T_nueva:.2f} K")


# Representamos ambas distribuciones en la misma gráfica.
fig, ax = plt.subplots()

ax.set_xlabel("v (m/s)")
ax.set_ylabel("f(v)")
ax.set_title("Maxwell Distribution")

ax.plot(v, N2, label="$N_2$ a 300 K")
ax.plot(
    v,
    f(v, 4.65e-26, T_nueva),
    label=f"$N_2$ a {T_nueva:.2f} K"
)

ax.axvline(
    v_max,
    color="r",
    label="Velocidad más probable\n a 300 K"
)

ax.legend(loc="upper right")
plt.show()


"""
"""
#7 Ec. de Kepler

#Cacular la posición de Marte en 80 días, utilizando M=E-epsilon sin E
#a) Encontrar función g(E) que permita aplicar punto fijo, E=g(E), si M=E-eps*sin(E))--> E=M+eps sinE--> g(E)=M+eps sinE
def g(E,M,epsilon):
    return M+epsilon*np.sin(E)

#b)Utilizar punto fijo para calcular E, con tol=0.001 rad y con E_0=M
T0=686.98
epsilon=0.09341
M=2*np.pi*80/T0

h= lambda E:g(E,M,epsilon)

raiz,error,n, Ei =PuntoFijo(h,M,100,0.001)

#c) Representar como ha ido cambiando E_i con cada iteración hasta converger

fig, ax=plt.subplots()

ax.plot(range(len(Ei)), Ei,"o-", color="red")

#range(len(Ei)) será equivalente a range(#NUMERO DE VALORES DE EI)=0,1,2,3,..., N

ax.set_xlabel("Número de iteración i")
ax.set_ylabel("$E_i$ $mathrm{(rad)}$")
ax.set_title("Convergencia Kepler bajo método del punto fijo")
ax.grid()

plt.show()

#d)Representar órbita completa de Marte, calculando su posición en el día 80
#Datos Marte
a=227.9391e6
epsilon=0.09341
T0=686.98

#Valor de tiempo x cada día
t=np.arange(0,T0+1,1)

#Coordenadas x e y dadas en enunciado:

X= []
Y=[]

for i in range (len(t)):
    M=2*np.pi*t[i]/T0
    
    h= lambda E: M+epsilon*np.sin(E)
    
    E,error, n , Ei =PuntoFijo(h,M,100,1e-10)
    
    x=a*np.cos(E)
    y=a*np.sqrt(1-epsilon**2)*np.sin(E)
    
    X.append(x)
    Y.append(y)
    
#Representar órtbita
fig, ax=plt.subplots()

ax.plot(X,Y,label="Órbita de Marte")

#Posicon en día 80
ax.scatter(X[80],Y[80], color="red", label="Marte día 80", zorder=3)
#Posición del Sol en foco Elipse
ax.scatter(a*epsilon,0, color="orange", s=300, label="Sol",zorder=3)
#zorder controla el orden de superposición de los objetos, mayor es el valor, más va por delante    

ax.set_xlabel("x (km)")
ax.set_ylabel("y (km)")
ax.set_title("Órbita de Marte")
ax.axis("equal")
ax.grid()

ax.legend(fontsize=8,loc="upper left")

plt.show()

#e) Resolver ec.Kepler usando Newton-Raphson.

def f(E, epsilon, M):
    return E-epsilon*np.sin(E)-M
def df(E,epsilon):
    return 1-epsilon*np.cos(E)

#Datos iniciales
T0=686.98
epsilon=0.09341
M=2*np.pi*80/T0

F= lambda E: f(E,epsilon,M)
dF= lambda E:df(E, epsilon)

raiz, P, n = Newton_R(F, dF, M, 100, 1e-10)
#P serán las parejas de iteraciones

print(f"Raíz: {raiz} \n Iteraciones: {n} \n")

E_newton=[]

for i in range(len(P)):
    E_newton.append(P[i][0])
    #utilizamos P[i][0]pq P es una tupla (E_i,f(E_i))
    
#Recalculamos punto fijo para comparar
M = 2*np.pi*80/T0

h = lambda E: M + epsilon*np.sin(E)

raiz_pf, error_pf, n_pf, E_pf = PuntoFijo(h, M, 100, 1e-10)

fig, ax=plt.subplots()
#Para comparar pondremos las 2 en una misma gráfica
ax.plot(range(len(P)), E_newton, marker="o", color="blue", markerfacecolor="cyan", markeredgecolor="blue",
        label= "Newton-Raphson",linestyle="--")
ax.plot(E_pf, linestyle="--", marker="o",
        color="red", markerfacecolor="orange",
        markeredgecolor="red", label="Punto fijo")

ax.set_xlabel("Número de iteración")
ax.set_ylabel(r"$E_i$ (rad)")
ax.set_title("Comparación de convergencia")
ax.grid()
ax.legend()

plt.show()

"""

#8. MÉTODO DE INTERPOLACIÓN LINEAL O REGULA FALSI

def RegulaFalsi(f, a, b, nmax, tol):

    #Comprobar que a no es raíz
    if np.abs(f(a)) < tol:
        return a, np.abs(f(a)), 0
    #Comprobar que b no es raíz
    if np.abs(f(b)) < tol:
        return b, np.abs(f(b)), 0
    #Comprobar que entre a y b hay raíz
    if f(a)*f(b) > 0:
        raise ValueError("No hay cambio de signo")

    for i in range(nmax):
        #POR SI ACASO comprobar que el denominador no se anula
        if f(b) == f(a):
            raise ValueError("División por cero: f(a) = f(b)")

        x = (a*f(b) - b*f(a))/(f(b) - f(a))

        Er = np.abs(f(x))

        if Er < tol:
            return x, Er, i+1

        if f(a)*f(x) < 0:
            b = x
        else:
            a = x

    return x, Er, nmax

# Comprobación con la función del enunciado
def f(x):
    return np.exp(x) - x**2

raiz, error, n = RegulaFalsi(f, -1, 0, 100, 1e-6)

print("Raíz:", raiz)
print("Error:", error)
print("Iteraciones:", n)


# 9. MÉTODO DE LA SECANTE

def Secante(f, a, b, nmax, tol):
    #Comprobar que a no es raíz
    if np.abs(f(a)) < tol:
        return a, np.abs(f(a)), 0
    #Comprobar que b no es raíz 
    if np.abs(f(b)) < tol:
        return b, np.abs(f(b)), 0
    
    for i in range(nmax):

        if f(a) == f(b):
            raise ValueError("División por cero")

        x = a - f(a)*(b-a)/(f(b)-f(a))

        Er = np.abs(f(x))

        if Er < tol:
            return x, Er, i+1
        
        a = b
        b = x
        

    return x, Er, nmax

"""

def f(x):
    return np.exp(x)-x**2

raiz, error, n = Secante(f, -1, 0, 100, 1e-6)

print("Raíz:", raiz)
print("Error:", error)
print("Iteraciones:", n)


# 10. PROBLEMA DE ALCANCE

def x1(t):
    return 3*t**6 - 2*t**5 + t + 25

def x2(t):
    return 4*t**6

# Función cuya raíz corresponde al alcance
def f(t):
    return x1(t)-x2(t)

# Calcular el instante de alcance
tiempo, error, n = Biseccion(f, 1, 3, 100, 1e-10)

posicion = x1(tiempo)

print("Tiempo de alcance:", tiempo, "s")
print("Posición de alcance:", posicion, "m")
print("Iteraciones:", n)

# Representación gráfica
t = np.linspace(0, 3, 500)

fig, ax = plt.subplots()

ax.plot(t, x1(t), label="Móvil 1")
ax.plot(t, x2(t), label="Móvil 2")

ax.scatter(tiempo, posicion, color="red",
           s=70, zorder=3, label="Punto de alcance")

ax.set_xlabel("Tiempo (s)")
ax.set_ylabel("Posición (m)")
ax.set_title("Problema de alcance")
ax.grid()
ax.legend()

plt.show()

"""

# 11. MÉTODO DE STEFFENSEN

def Steffensen(g, x0, nmax, tol):

    

    for i in range(nmax):

        x1 = g(x0)
        x2 = g(x1)

        denominador = x2 - 2*x1 + x0

        if abs(denominador) < 1e-14:
            if abs(x1-x0) < tol:
                return x0, abs(x1-x0), i+1
            raise ValueError("Denominador demasiado pequeño")

        x = x0 - (x1-x0)**2/denominador

        Er = abs(g(x)-x)

        if Er < tol:
            return x, Er, i+1

        x0 = x

    return x, Er, nmax

"""

# Funciones auxiliares del enunciado
def g1(x):
    return np.sqrt(2*x+3)

def g2(x):
    return 3/(x-2)


# Comparación con punto fijo
funciones = [g1, g2]
nombres = ["g1", "g2"]

for i in range(2):
    g = funciones[i]

    print("\nFunción:", nombres[i])

    raiz, error, n, valores = PuntoFijo(g, 4, 100, 1e-4)

    print("Punto fijo:")
    print("Raíz:", raiz)
    print("Iteraciones:", n)

    raiz, error, n = Steffensen(g, 4, 100, 1e-4)

    print("Steffensen:")
    print("Raíz:", raiz)
    print("Iteraciones:", n)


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