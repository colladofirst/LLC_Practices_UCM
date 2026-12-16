import numpy as np
import FUNCIONES2_LCC as f2

def f(x):
    return x**3 - x + 0.2

def df(x):
    return 3*x**2 - 1

intervalos = f2.Buscar_Intervalos(f, -2, 2, n=100)
print(intervalos)

for a,b in intervalos:
    x_B,err_B,it_B,P_B=f2.Biseccion(f, a, b, 100, 1e-10)
    x_N,err_N,it_N,P_N=f2.Newton_Raphson(f, df, (a+b)/2, 100, 1e-10)
    
    print(f"Método de la bisección:\n{x_B:.10f},{err_B:.5f},{it_B}")
    print(f"Método de Newton:\n{x_N:.10f},{err_N:.5f},{it_N}")
    
x0=0.6

_,_,_,P_N06=f2.Newton_Raphson(f, df, x0, 100, 1e-10)

f2.Plot_Convergencia(f, ["Newton"], [P_N06])
