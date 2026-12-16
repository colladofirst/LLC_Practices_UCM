import numpy as np
import FUNCIONES3_LCC as f3

A=np.array([[4,1,1],
            [1,4,1],
            [1,1,4]])

b=np.array([7,10,13])

R_J=f3.Radios_Espectrales(A, "J",1)
R_GS=f3.Radios_Espectrales(A, "GS",1)

"""
Ambos convergen pues R<1

"""
x0=np.array([0,0,0])
x_J,it_J,err_J = f3.Jacobi(A, b, x0, 1e-5, 1000)
x_GS,it_GS,err_GS=f3.Gauss_Seidel(A, b, x0, 1e-5, 1000)
