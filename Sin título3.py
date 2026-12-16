import numpy as np
import FUNCIONES2_LCC as f2

def f(x):
    return x**3+x-1
def df(x):
    return 3*x**2+1
x_B, Er_B, it_B, P_B = f2.Biseccion(f, 0, 1, 100, 1e-8)
x_N, Er_N, it_N, P_N=f2.Newton_Raphson(f, df,0.5 , 100 , 1e-8)

def g1(x):
    return 1-x**3

def g2(x):
    return 1/(1+x**2)

"""
No sé que es |g'_i(r)| 
"""

x_PJ1,Er_PJ1,it_PJ1,P_PJ1,G_PJ1=f2.PuntoFijo(g1, 0.5, 100, 1e-8)
x_PJ2,Er_PJ2,it_PJ2,P_PJ2,G_PJ2=f2.PuntoFijo(g2, 0.5, 100, 1e-8)

"""
No me acuerdo que representa o que es abs(f(r))
"""

metodos=["Bisección","Newton","Punto fijo g1", "Punto fijo g2"]
historiales=[P_B,P_N,P_PJ1[:15],P_PJ2]
f2.Plot_Convergencia(f, metodos, historiales)