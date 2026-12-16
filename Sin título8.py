import numpy as np
import FUNCIONES3_LCC as f3

A = np.array([
    [1.00, 0.75, 0.75],
    [0.75, 1.00, 0.75],
    [0.75, 0.75, 1.00],
])
b = np.array([3.0, 3.25, 3.5])
x0 = np.zeros_like(b)
omegas = np.linspace(0.05, 1.20, 116)


R_J=f3.Radios_Espectrales(A, "J",1)
R_GS=f3.Radios_Espectrales(A, "GS",1)

print(f"Radio espectral método de Jacobi: {R_J:.3f}")
print(f"Radio espectral método de Gauss-Seidel: {R_GS:.3f}")

R_JA=f3.Radios_Espectrales(A, "Ja",omegas)
omega_opt=omegas[np.argmin(R_JA)]
omega_conv=omegas[R_JA<1]

import matplotlib.pyplot as plt

fig, ax=plt.subplots()

ax.set_title("Representación Convergencia Jacobi Amortiguado")
ax.set_xlabel(r"$\omega$")
ax.set_ylabel(r"$ \rho $")

ax.axhline(1,color="red", linestyle="--")

ax.plot(omegas,R_JA,label=r"$\rho(\omega)$", color="pink")
ax.scatter(omega_opt,R_JA[np.argmin(R_JA)], label=r"$\omega $ óptimo")

ax.grid()
ax.legend()

x_JA1,it_JA1,err_JA1,_= f3.Jacobi_amortiguado(A, b, x0, 0.5, 1e-8, 1000)
x_JA2,it_JA2,err_JA2,_= f3.Jacobi_amortiguado(A, b, x0, omega_opt, 1e-8, 1000)

print(f"-Iteraciones con omega=0.5: {it_JA1}\n-Iteraciones con omega optimo:{it_JA2}")

err1_np=np.linalg.norm(A@x_JA1-b)
err2_np=np.linalg.norm(A@x_JA2-b)

print(f"Norma de omega=0.5{err1_np:.3e}\nNorma de omega optimo:{err2_np:.3e}")

it=[]
omega_conv=omega_conv[:-1]

for w in omega_conv:
    _,IT,_,_=f3.Jacobi_amortiguado(A, b, x0, w, 1e-8, 2000)
    it.append(IT)
    
it=np.array(it)

omega_it=omega_conv[np.argmin(it)]

print(f3.Radios_Espectrales(A, "Ja",[0.8]))

fig, ax= plt.subplots()

ax.set_title("Representación Convergencia Jacobi Amortiguado")
ax.set_xlabel(r"$\omega$")
ax.set_ylabel("nº Iteraciones")

ax.plot(omega_conv,it,label=r"$it(\omega)$", color="pink")
ax.scatter(omega_it,it[np.argmin(it)], label=r"$\omega $ óptimo")

ax.grid()
ax.legend()

print(f"El ómega óptimo en cuanto al Radio Espectral es{omega_opt:.5f}\nEl ómega óptimo en cuanto a iteraciones es {omega_it:.5f}")