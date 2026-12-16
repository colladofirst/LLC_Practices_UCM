import numpy as np
import matplotlib.pyplot as plt

#1. Crea func. que calcule derivadas

def Derivada(f,x0,h,metodo):
    
    if(metodo=="2ad"):
        
        D=(f(x0+h)-f(x0))/h
        
    elif(metodo=="2ce"):
        
        D=(f(x0+h)-f(x0-h))/(2*h)
        
    elif(metodo=="3ad"):
        
        D=(-3*f(x0)+4*f(x0+h)-f(x0+2*h))/(2*h)
    
    elif metodo=="4ce":
        D=(f(x0-2*h)-8*f(x0-h)+8*f(x0+h)-f(x0+2*h))/(12*h)
        
    else: 
        raise ValueError("Método incorrecto")
        
    return D

def f(x):
    return 1/x

    
print(Derivada(f,1,0.1,"2ad"))
print(Derivada(f,1,0.5,"2ad"))
print(Derivada(f,1,1.5,"2ad"))

print(Derivada(f,1,0.1,"2ce"))
print(Derivada(f,1,0.5,"2ce"))
print(Derivada(f,1,1.5,"2ce"))


print(Derivada(f,1,0.1,"3ad"))
print(Derivada(f,1,0.5,"3ad"))
print(Derivada(f,1,1.5,"3ad"))


h = np.array([0.1, 0.5, 1.5])

E_2ad = np.array([0.090909, 0.333333, 0.6])
E_2ce = np.array([0.010101, 0.333333, 1.8])
E_3ad = np.array([0.015152, 0.166667, 0.45])

x = np.arange(len(h))
w = 0.25

fig, ax = plt.subplots()

ax.bar(x-w, E_2ad, width=w, label="2ad")
ax.bar(x, E_2ce, width=w, label="2ce")
ax.bar(x+w, E_3ad, width=w, label="3ad")

ax.set_xticks(x)
ax.set_xticklabels(h)

ax.set_xlabel("Tamaño del paso h")
ax.set_ylabel("Error absoluto")
ax.set_title("Comparación de métodos de diferenciación")

ax.legend()
ax.grid(axis="y", alpha=0.25)
ax.set_axisbelow(True)

plt.tight_layout()
plt.show()

#2. Calcula derivada si en lugar de función tenemos pares de datos
def Derivada_datos(x,y,metodo):
    
    n=len(x)
    D=np.zeros(n)
    
    if metodo=="2ad":
        
        for i in range(n-1):
            D[i]= (y[i+1]-y[i])/(x[i+1]-x[i])
            
        D[-1]=(y[-1]-y[-2])/(x[-1]-x[-2])
        
    elif metodo=="2ce":
        
        for i in range(1,n-1):
            D[i]=(y[i+1]-y[i-1])/(x[i+1]-x[i-1])
            
        D[0]=(y[1]-y[0])/(x[1]-x[0])
        D[-1]=(y[-1]-y[-2])/(x[-1]-x[-2])
        
    elif metodo=="3ad":
        for i in range(n-2):
            h=x[i+1]-x[i]
            
            D[i]=(-3*y[i]+4*y[i+1]-y[i+2])/(2*h)
            
            
        for i in range(n-2,n):
            h=x[i]-x[i-1]
            
            D[i]=(3*y[i]-4*y[i-1]+y[i-2])/(2*h)
            
    elif metodo=="4ce":

        if n<5:
            raise ValueError("Se necesitan al menos 5 puntos")

        h=(x[-1]-x[0])/(n-1)

        for i in range(2,n-2):

            D[i]=(y[i-2]-8*y[i-1]+8*y[i+1]-y[i+2])/(12*h)

        # Primeros dos puntos: 3ad
        for i in range(2):
            
            D[i]=(-3*y[i]+4*y[i+1]-y[i+2])/(2*h)

        # Últimos dos puntos: 3 puntos hacia atrás
        for i in range(n-2,n):

            D[i]=(3*y[i]-4*y[i-1]+y[i-2])/(2*h)
            
    else:
        raise ValueError("Método Incorrecto")
    
    
    return D

#b)

x=np.array([0.952,1.015,1.079,1.142,1.206,1.269,1.333,1.396,1.460,1.523])
y=np.array([-0.832,-0.866,-0.896,-0.922,-0.9458,-0.964,-0.978,-0.989,-0.997,-1])

print("1º Método:\n",Derivada_datos(x, y, "2ad"))
print("2º Método:\n",Derivada_datos(x, y, "2ce"))
print("3º Método:\n",Derivada_datos(x, y, "3ad"))


def Segunda_Derivada(f,x0,h):

    D2=(f(x0+h)-2*f(x0)+f(x0-h))/h**2

    return D2

def Segunda_Derivada_Datos(x,y):

    n=len(x)
    h=(x[-1]-x[0])/(n-1)
    D2=np.zeros(n)

    for i in range(1,n-1):

        D2[i]=(y[i+1]-2*y[i]+y[i-1])/h**2

    # Extremo inicial
    D2[0]=(2*y[0]-5*y[1]+4*y[2]-y[3])/h**2

    # Extremo final
    D2[-1]=(2*y[-1]-5*y[-2]+4*y[-3]-y[-4])/h**2

    return D2

def Plot_Orden_Precision(f,x0,h,D_exacta):

    metodos=["2ad","2ce","3ad","4ce"]

    fig,ax=plt.subplots()
    P=[]
    for metodo in metodos:

        D=Derivada(f,x0,h,metodo)
        E=np.abs(D-D_exacta)

        mask=E>0

        X=np.log(h[mask])
        Y=np.log(E[mask])

        p=np.polyfit(X,Y,1)
        P.append(p[0])

        ax.scatter(X,Y,s=10)

        ax.plot(X,np.polyval(p,X),
                label=f"{metodo}: p={p[0]:.3f}")

    ax.set_xlabel("ln(h)")
    ax.set_ylabel("ln(E)")
    ax.set_title("Orden de precisión experimental")
    ax.legend()
    ax.grid()

    plt.show()
    return np.array(P)
    
h=np.logspace(-3,-2,100)

p=Plot_Orden_Precision(f,1,h,-1)
print("\n ORDENES DE PRECISON:",p)

def Plot_h_Optimo(f,x0,h,D_exacta):

    metodos=["2ad","2ce","3ad","4ce"]

    fig,ax=plt.subplots()
    
    H=[]

    for metodo in metodos:

        D=Derivada(f,x0,h,metodo)
        E=np.abs(D-D_exacta)

        i=np.argmin(E)

        h_opt=h[i]
        E_min=E[i]
        H.append(h_opt)
        

        linea,=ax.loglog(h,E,
                         label=f"{metodo}: h={h_opt:.2e}")

        ax.scatter(h_opt,E_min,
                   color=linea.get_color(),s=60)

    ax.set_xlabel("h")
    ax.set_ylabel("Error absoluto")
    ax.set_title("Determinación del paso óptimo")
    ax.legend()
    ax.grid()

    plt.show()
    
    return np.array(H)
    
h=np.logspace(-16,-1,1000)

H=Plot_h_Optimo(f,1,h,-1)

print("\n H OPTIMO: ",H)

#INTEGRACIÓN FUNCIÓN

def Integral(f, a, b, metodo):

    if metodo == "T":
        h = b-a
        I = h/2*(f(a)+f(b))

    elif metodo == "S13":
        h = (b-a)/2
        I = h/3*(f(a)+4*f(a+h)+f(b))

    elif metodo == "S38":
        h = (b-a)/3
        I = 3*h/8*(f(a)+3*f(a+h)+3*f(a+2*h)+f(b))

    else:
        raise ValueError("Método Incorrecto")

    return I


I_T = Integral(np.sin, 0, np.pi, "T")
I_S13 = Integral(np.sin, 0, np.pi, "S13")
I_S38 = Integral(np.sin, 0, np.pi, "S38")

print(I_T)
print(I_S13)
print(I_S38)

#INTEGRAL SOBRE ARRAYS

def Integral_Datos(x, y, metodo):

    n = len(x)-1
    h = (x[-1]-x[0])/n
    I = 0

    if metodo == "T":

        for i in range(n):
            I += h/2*(y[i]+y[i+1])

    elif metodo == "S13":

        r = n % 2

        for i in range(0, n-r, 2):
            I += h/3*(y[i]+4*y[i+1]+y[i+2])

        if r == 1:
            I += h/2*(y[-2]+y[-1])

    elif metodo == "S38":

        r = n % 3

        for i in range(0, n-r, 3):
            I += 3*h/8*(y[i]+3*y[i+1]+3*y[i+2]+y[i+3])

        if r == 1:
            I += h/2*(y[-2]+y[-1])

        elif r == 2:
            I += h/3*(y[-3]+4*y[-2]+y[-1])

    else:
        raise ValueError("Método Incorrecto")

    return I

#INTEGRACIÓN EXTENDIDA

def Integral_Extendida(f,a,b,n,metodo):

    x = np.linspace(a,b,n+1)
    y = f(x)

    return Integral_Datos(x,y,metodo)

for metodo in ["T","S13","S38"]:
    
    I = Integral_Extendida(np.sin,0,np.pi,12,metodo)
    E = abs(I-2)
    
    print(metodo,I,E)


x = np.array([0., 0.314, 0.628, 0.942, 1.256,
              1.570, 1.884, 2.199, 2.513, 2.827, 3.141])

y = np.array([0., 0.309, 0.587, 0.809, 0.951,
              1., 0.951, 0.809, 0.587, 0.309, 0.])

from scipy.integrate import trapezoid, simpson

I_T = Integral_Datos(x, y, "T")
I_S13 = Integral_Datos(x,y, "S13")
I_S38 = Integral_Datos(x,y, "S38")

print(I_T)
print(I_S13)
print(I_S38)

I_T = trapezoid(y, x=x)
I_S13 = simpson(y, x=x)

print(I_T)
print(I_S13)



def Plot_Integra_Datos(f,a,b,n,metodo):

    fig,ax=plt.subplots()

    x=np.linspace(a,b,n+1)
    y=f(x)

    Ax=np.linspace(a,b,1000)

    ax.plot(Ax,f(Ax),color="red",label="$f(x)$")
    ax.scatter(x,y,color="black")
    
    I=Integral_Datos(x,y,metodo)

    ax.set_title(f"Método {metodo}, $I={I:.6f}$")
    ax.set_xlabel("x")
    ax.set_ylabel("f(x)")

    if metodo=="T":

        for i in range(n):
            ax.fill_between(x[i:i+2],y[i:i+2],0,
                            color="blue",alpha=0.2,
                            edgecolor="black")
    elif metodo=="S13":

        if n%2!=0:
            raise ValueError("n debe ser par")

        for i in range(0,n,2):

            xi=x[i:i+3]
            yi=y[i:i+3]

            p=np.polyfit(xi,yi,2)

            xx=np.linspace(x[i],x[i+2],100)
            yy=np.polyval(p,xx)

            ax.fill_between(xx,yy,0,color="blue",
                        alpha=0.2,edgecolor="black")
            
    elif metodo=="S38":

        if n%3!=0:
            raise ValueError("n debe ser múltiplo de 3")

        for i in range(0,n,3):
            
            xi=x[i:i+4]
            yi=y[i:i+4]

            p=np.polyfit(xi,yi,3)

            xx=np.linspace(x[i],x[i+3],100)
            yy=np.polyval(p,xx)

            ax.fill_between(xx,yy,0,color="blue",
                        alpha=0.2,edgecolor="black")

    else:
        raise ValueError("Método incorrecto")

    ax.legend()
    plt.show()
    
Plot_Integra_Datos(np.exp,0,1,6,"T")
Plot_Integra_Datos(np.exp,0,1,6,"S13")
Plot_Integra_Datos(np.exp,0,1,6,"S38")