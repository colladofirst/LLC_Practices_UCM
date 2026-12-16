import numpy as np
import matplotlib.pyplot as plt


def Ajuste_Polinomico(x_d, y_d, nmax,ancho=0.15):
    x_d = np.asarray(x_d, dtype=float)
    y_d = np.asarray(y_d, dtype=float)

    if x_d.ndim != 1 or y_d.ndim != 1 or len(x_d) != len(y_d):
        raise ValueError("x_d e y_d deben ser vectores de la misma longitud")

    P = []
    R = []
    rmse = []

    x = np.linspace(x_d.min(), x_d.max(), 1000)
    fig, ax = plt.subplots(1, 2, figsize=(13, 5), constrained_layout=True)

    ax[0].scatter(x_d, y_d, color="orange", label="Experimental Data")

    # Cambiar en función del ejercicio.


    for grado in range(nmax + 1):
        c = np.polyfit(x_d, y_d, grado)
        p = np.poly1d(c)
        residuo = y_d - p(x_d)

        P.append(p)
        R.append(residuo)
        rmse.append(np.sqrt(np.mean(residuo**2)))

        linea, = ax[0].plot(x, p(x), label=f"Grado {grado}")
        desplazamiento = (grado - nmax / 2) * ancho
        ax[1].bar(
            x_d + desplazamiento, residuo, width=ancho, color=linea.get_color(), label=f"Grado {grado}",
        )

    ax[0].set(title="Ajustes por mínimos cuadrados", xlabel="x", ylabel="y")
    ax[1].set(title="Residuos", xlabel="x", ylabel="Dato − ajuste")
    ax[1].axhline(0, color="black", linestyle="--", linewidth=1)

    ax[0].legend()
    ax[0].grid()
    ax[1].grid(axis="y")
    ax[1].legend()
    plt.show()

    return P, R, rmse


def Grafica_RMSE(rmse):
    grados = range(len(rmse))

    fig, ax = plt.subplots()
    ax.plot(grados, rmse, "o-")
    ax.set_xticks(grados)
    ax.set(
        xlabel="Grado del polinomio",
        ylabel="RMSE",
        title="Error del ajuste en los nodos",
    )
    ax.grid()
    plt.show()

"""
Para derivar un objeto poly1d usa: np.polyder(p,m), p=polinomio que se deriva, m=orden de la derivada, por defecto m=1.
"""