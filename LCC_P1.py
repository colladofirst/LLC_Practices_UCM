
"""
FUNCIONES FORMA:
    
    def NOMBRE (p1,p2,p3...):
        
        CODIGO
        
        return r1,r2...
    

#1.10

def mifun(A):
    E=A[0]+A[1]**2
    D=A[0]-A[1]**-1
    
    return E,D

uno=1
dos=2

resultado=mifun([uno,dos]) #resultado será una TUPLA con resultado[0]=E y resultado [1]=D

print(resultado)

me, da =mifun(resultado) #me será el E generado con la variable resultado y da el D generado con la variable resultado

la, risa =mifun(mifun([uno,dos])) #de nuevo

print (me, da, la, risa)

####ESTRUCTURAS CONDICIONALES Y BUCLES EN PYTHON

#1.11

def potencia(x,n=2): #Este "n=2" obliga a que n=2 en caso de que no se introduzca un n en su invocación 
    #no comprobaremos si la entrada es correcta
    
    result=1
    
    for i in range(n):
        result=result*x
        
    return result

#invocación:
    
TresAlCubo = potencia(3,3)
CuatroAlCuadrado=potencia(4)
    
print(TresAlCubo,"\t", CuatroAlCuadrado)


#1.12

def SumaInversosImpares (n):
    
    S_t=0
    
    for i in range(1,2*n,2): #1º letra es el inicio, 2º letra el final, la 3º los saltos
      S_t += 1/(i)
      
    return S_t

Suma1=SumaInversosImpares(3)
Suma2= 1 +1/3 +1/5

print(Suma1, "\t",Suma2)
    


#1.13

def Fibonacci ():
    F_1=1
    F_2=2
    F_n=[F_1,F_2]
    
    for i in range(2,100):
        F_n.append(F_1+F_2) #con .append añadimos la suma al final de la lista
        F_1=F_2
        F_2=F_n[i]
        
    return F_n

def Guardar_lista (F_n):
    a=1
    lista= []
    i=0
    while (a<=100):
        lista.append(a)
        a=F_n[i]
        i+=1
        
    return lista


#1.14

def ListaInv (Lista, n):
    aux=0
    LInv=[0] * n #CON ESTE  [0]*n CREAMOS UNA LISTA VACIA DE N ELEMENTOS 
    for i in range(n):
        aux=Lista[i]
        LInv[n-1-i]=aux #RECUERDA QUE LAS LISTAS EMPIEZAN EN [0] por eso el -1--> n -1 -0 
    
    return LInv

L1= ["Hola", " mundo" , 33, 50]
L2= ListaInv(L1,4)

#1.15
def SumaVectorEscalar (v,a):
    suma=[0]*len(v) #LA FUNCIÓN len(v) devuelve el número de elementos de una lista
    
    for i in range (len(v)):
        suma[i]=v[i]+a
    
    return suma

v1=[2,1,-3]
c=-1
v2=SumaVectorEscalar(v1, c)

print(v2)

#1.16

def SumaMatriz (A,B):

 if len(A)!=len(B) or len(A[0]) != len(B[0]): #Comprobar que ambas matrices tienen la misma dimensión
     return "No se puede realizar la suma"
 else:
     
     #Para crear una matriz se hace lo siguiente:
    C= []
         
    for i in range (len(A)):
        C.append([0] * len (A[0]))
     
     for i in range (len(A)):
         for j in range (len(A[0])):
             C[i][j]=A[i][j]+B[i][j]
    return C

#1.17

def ProductoMatriz (A,B):
    
    if len(A[0])!= len(B):
        return "No se puede realizar el producto"
    
    else:
        
        C= []
        #Aquí la matriz producto debe tener las filas de A y las columnas de B        
        for i in range(len(A)):
            C.append([0]*len(B[0]))
        
        for i in range(len(C)):
            for j in range (len(C[0])):
                for k in range(len(A[0])):
               C[i][j] = C[i][j] + A[i][k] * B[k][j]
               
        #Para la multiplicación hay que ir sumando los resultados del producto de la columna de A con los de la fila de B
        
        return C


import numpy as np
a = np. array ([1 ,2 ,3]) # Vector fila

b = np. array ([[1] ,[2] ,[3]]) # Vector columna

c = np. array ([[1 , 2, 3] ,[4 , 5, 6]]) # Matriz 2x3

d = np. array ([[1 ,4] ,[2 ,5] ,[3 ,6]]) # Matriz 3x2

#e = np. array ([[1 , 2, 3] ,[4 , 5]]) # da error pq falta el elemento e_23

# Seleccion de elementos de un array :
n = c[0 ,1]
du = c[0]
duf = c[: ,1] #el : significa todos, en este caso todas las filas
duc = c[1 ,:] #el : significa todos, en este caso todas las columnas
dd = c [0:2 ,1:3] #el : significa todos, en este caso todas las filas de la 0 a la 2 y todas las columnas de la 1 a al 3
#En el caso del dd se denomina slicing, inicio:fin --> se incluye el inicio pero no el fin


Created on Wed Sep  9 11:39:15 2026

@author: Equipo2
"""

import numpy as np

"""
a = np.array([1,2,3])
# Vector fila
3 b = np.array([[1],[2],[3]]) # Vector columna
4 c = np.array([[1, 2, 3],[4, 5, 6]]) # Matriz 2x3
5 d = np.array([[1,4],[2,5],[3,6]]) # Matriz 3x2
6 e = np.array([[1, 2, 3],[4, 5]]) # da error, ¿por qu´e?
7 # Selecci´on de elementos de un array:
8 n = c[0,1]
9 du = c[0]
10 duf = c[:,1]
11 duc = c[1,:]
12 dd = c[0:2,1:3]

#FUNCIONES IMPORTANTES NUMPY

rccos- np.arctan- np.radians- np.degrees- np.exp- np.log- np.log10- np.round- np.ceil- np.floor- np.shape- np.size- np.reshape- np.arange- np.linspace- np.zeros- np.ones- np.eye- np.identity- np.diag- np.transpose o .T- np.linalg.inv- np.linalg.matrix_power- np.append- np.insert- np.max- np.min- np.argmax- np.argmin- np.flip- np.sum- np.mean



#2.4

x_esc=2
y_esc=3

x_vect=np.array([1,1,1])
y_vect=np.array([0,-1,3])




#2.6 --> #1.15,1.16,1.17 con np.array

#Funcion entrada vector + escalar y suma de ambas variables

def SumaVectorEscalarNumpy (v,a):
    v_suma= v + a
    return v_suma

u_suma=SumaVectorEscalarNumpy(np.array([0,0,0]), 1)

#Funcion entrada 2 M y suma

def SumaMatricesNumpy (M,P):
    
    if (np.shape(M)==np.shape(P)):
     SumaMatrices=M+P
     return SumaMatrices
 
    else:
        raise ValueError("Las matrices deben tener mismo orden")


B=np.array([[1,0,0],
           [0,1,0],
           [0,0,1]])

C=np.array([[0,1,1],
           [1,0,1],
           [1,1,0]])

D=np.array([1,3,2])



A_suma=SumaMatricesNumpy(B, C)
A1_suma=SumaMatricesNumpy(B, D)

# FUNCION ENTRADA DOS MATRICES SALIDA SU PRODUCTO

def ProductoMatrizNumpy(M,P):
    if (np.shape(M)[1]==np.shape(P)[0]):
        MP=M@P
        return MP
    else:
        raise ValueError("El orden de las matrices no es compatible con su producto")
    
BC=ProductoMatrizNumpy(B, C)

print(B,"\n\n",C, "\n\n",BC)


#2.6 


#OPCIÓN "ESTILO C"
def ValorMedio (lista):
    acum=0
    aux=0
    for i in range(np.size(lista)):
        if (type(lista[i]) == float or type(lista[i]) == int):
            aux=lista[i]
            acum=acum + aux
        else:
            aux=aux
            acum=acum
    return acum/np.size(lista)

#PYTHON style

def valor_medio (x):
    x=np.array(x,dtype=float) #Esta función transforma una lista o similar a un array del type que desees
    
    if x.size !=0:
        return np.sum(x)/x.size
    else:
        raise ValueError("Vector de datos vacio")
    
    

#ESTILO C++

def DesviacionTipica(lista):
    media=ValorMedio(lista)
    acum=0
    for i in range(np.size(lista)):
        acum=acum + (lista[i]-media)**2
    
    return np.sqrt(acum/np.size(lista))

# PYTHON STYLE

def desviacion_tipica(x):
    x=np.asarray(x,dtype=float)
    
    if(x.size!=0):
        media=valor_medio(x)
        diff_cuadrado=(x-media)**2
        
        return np.sqrt(np.sum(diff_cuadrado)/x.size)
    else:
        raise ValueError("Vector de datos vacio")
    
    
lista=[0,10,5]
media1=ValorMedio(lista)
desviacion1=DesviacionTipica(lista)

media2=np.mean(lista)
desviacion2=np.std(lista)


#2.7 INTERPRETA EL RESULTADO

M=np.array([[1,2,3],[4,5,6],[7,8,9]])

N=np.array([[2,3,4],[5,6,7],[8,9,10]])

y1=M!=2 # cambiar < por <=, >, >=, ==, !=
print(y1)
P=M[y1]
Q=N[y1]
y2=np.any(M<2)
y3=np.any(M<2,0) 
y4=np.any(M<2,1)
y5=np.all(M>=2)
y6=np.all(np.any(M<2))
index=np.argwhere(M>2)
y7=np.any(M<2) | np.any(N>4) # cambiar & (equivalente a and) por | (equivalente a or
        

#2.8 

x=np.array([-1,0,2,4,-2,3,1,4,7,0,-3,-1])

#Poner a -5 los elementos de x<0

print(x)

#C++ style

for i in range (np.size(x)):
    if(x[i]<0):
        x[i]=-5
        
print("\n\n",x)
  
#python style

y=x.copy()

y[y<0]=-5 #En el array y seleciona sus elementos según la condición y los sustituye por el valor deseado

print(y) 

#Sumar 2 a los elementos >5

#C++ style

x=np.array([-1,0,2,4,-2,3,1,4,7,0,-3,-1])

for i in range(np.size(x)):
    if(x[i]>5):
        x[i]=x[i]+2
    
print("\n\n",x)

#python style

y=x.copy()

condicion=(y>5)
y[condicion]+=2

#Crear x' cuyos elementos mayores a la media sean ahora un 1 y un 0 en los menores a la media

x=np.array([-1,0,2,4,-2,3,1,4,7,0,-3,-1])

x_media=np.mean(x)
y=np.array([0]*np.size(x))
for i in range(np.size(x)):
    if (x[i]>=x_media):
        y[i]=1
    else:
        y[i]
print(y)

#Asignar a cero los elementos pares (usar %)

x=np.array([-1,0,2,4,-2,3,1,4,7,0,-3,-1])

for i in range(np.size(x)):
    if (x[i]%2==0):
        x[i]=0

print (x)

x=np.array([-1,0,2,4,-2,3,1,4,7,0,-3,-1])

#Cambiar signo aquellas componentes 2<=x[i]<5

for i in range(np.size(x)):
    if (x[i]>=2 and x[i]<5):
        x[i]=x[i]*-1

print(x)



#2.9 funcion con entrada vector y salida posicion y contenido del 1º elemento negativo, sino hubiese devoler "No hay ningun elemento negativo"

#funcion  típica C++
def PosYValor1erNegativo(x):
    Pos=0
    while(Pos<np.size(x) and x[Pos]>=0): #Aquí el orden de la lógica y posteriormente de como actualizamos las variables importa,
                                        #si cambiamos la lógica el bucle se rompe, cambiando las variables nos quedamos con un valor incorrecto
        
        Pos+=+1
        Valor=x[Pos]
    if (Pos==np.size(x)):
        return "No hay valor negativo"
    else:
        return Pos+1,Valor 

#funcion estilo python
def pos_valor_1er_negativo(x):
    x=np.asarray(x)
    
    posicion_negativa=np.flatnonzero(x <0 ) #Esta funcion devuelve los índices donde la condicion es True, solo para vectores!!!
    
    #np.argwhere devuelve las coordenadas donde una condicion es verdadera
    
    if posicion_negativa.size==0:
        raise ValueError("No hay ningun elemento negativo")
    else:
        posicion=posicion_negativa[0]+1
        valor=x[posicion]
        return posicion,valor

x_1=np.array([0,1,-2,0])
datos_x=PosYValor1erNegativo(x_1)

"""

import numpy as np
import random


"""
#2.10 funcion que dado un v devuelve el menor valor y la posicion sin usar numpy

def MinValorYPos(v):
    v=np.array(v,dtype=float)
    
    minimo= v[0]
    posicion=1
    
    for i in range (v.size):
        
        if minimo > v[i]:
            minimo=v[i]
            posicion=i+1
    
    return minimo, posicion

v=[0,-2,3,5,6]
u=(0,-2,3,5,6)

datos1=MinValorYPos(v)
datos2=MinValorYPos(u)


#2.11

#a) Genera vector de 100 elementos con temperaturas entre 30º y 50º
#Error de lectura con valor -999 en la posicion 15,42,88. Transforma vector en M 10x10

v=np.array([0]*100)
#ES MÁS UTIL USAR v=np.arange(100)

for i in range (v.size):
    v[i]=random.randint(30,50)
v[15]=-999
v[88]=-999
v[42]=-999

matriz=v.reshape(10, 10) #SUPER IMPORTANTE ESTA FUNCION

#b) Calcula media ignorando errores

def media(M):
    M=np.array(M)
    suma=0
    n_error=0
    for i in range(M.shape[0]):
        for j in range (M.shape[1]):
            if(M[i][j]<=50 & M[i][j]>=30):
                suma=suma+M[i][j]
            else:
                n_error+=1
    
    return suma/(M.size-n_error)
  
media1=media(matriz)


#c) Usa np.argwhere para obtener (i,j) de los valores cuya temp sea 10%>media

posiciones=np.argwhere(matriz>(media1+media1*0.1))
      


#2.12 Crea "dec2bin.entero" entrada: int, salida v con contenido de numeros en binario
# Usa / , % y np.floor
  
def dec2binentero(a):
    
    resto=a%2

    v=[]
    
    while ( a!= 0 ):
        
        resto=a%2
        
        v.insert(0,int(resto))
        
        a = np.floor(a/2)
        
    return v
            
            
bin_11=dec2binentero(11)
h=bin(11)

bin_35=dec2binentero(35)
y=bin(35)


def bin2dec_entero(v):
    
    v=np.array(v)
    
    R=0
    a=0
    for i in range (v.size-1):
        
        R=v[i]
        
        a= R + a*2
        
    
    return a

d=bin2dec_entero(bin_11)
e=bin2dec_entero(bin_35)


#2.14 Crea dec2bin_decimal que ante 0<a<1 devuelva su equivalente en binario

def dec2bin_decimal(k):
    
    if (k>=0 and k<=1):
        
        v=[]
        
        while ( k != 0 and len(v)<10):
            
            k=k*2
            z=int(k)
            k=k-z
            v.append(z)
        
        return np.array(v)
            
        
    else:
        raise ValueError("El numero debe ser fraccionario entre 0 y 1")
    
prueba=dec2bin_decimal(0.125)


#3.1 Usando print y la sintaxis F-string escribe pi con sus primeros 10 dígitos
print(f"{np.pi:.10f}")
#F-string implica una f y "", para meter valores como tal {}
#Para acortar decimales de una variable a--> {a:.nf} n es el numero de decimales 
#Con la f haces referencia a los decimales, con la e notacion científica

#3.2 Usando print escribe e con 2 decimales en una linea y 8 en la siguiente
print(f"{np.e:.2f}\n{np.e:.8f}")



#3.3 Sea x, printea las siguientes opciones
x=174

#a) entero
print (f"{x}")

#b) entero reservando 4 columnas

print(f"{x:4d}") #Reserva un ancho mín de 4 caracteres

#c) entero reservando 4 columnas y rellenando con 0's

print(f"{x:04d}")

#d) entero con signo +

print(f"{x:+d}")

#e) numero real con 2 decimales

print(f"{x:.2f}")

#f) numero real con notacion científica

print(f"{x:.2e}")


#3.4 Crea 5 vectores aleatorios y guarda sus contenidos utilizando las siguientes instrucciones

v1=np.arange(np.random.randint(0, high=100, size=None, dtype=int))
v2=np.arange(np.random.randint(0, high=100, size=None, dtype=int))
v3=np.arange(np.random.randint(0, high=100, size=None, dtype=int))
v4=np.arange(np.random.randint(0, high=100, size=None, dtype=int))
v5=np.arange(np.random.randint(0, high=100, size=None, dtype=int))

for i in range (v1.size):
    v1[i]=np.random.randint(0, high=100, size=None, dtype=int)
for i in range (v2.size):
    v2[i]=np.random.randint(0, high=100, size=None, dtype=int)
for i in range (v3.size):
    v3[i]=np.random.randint(0, high=100, size=None, dtype=int)
for i in range (v4.size):
    v4[i]=np.random.randint(0, high=100, size=None, dtype=int)
for i in range (v5.size):
    v5[i]=np.random.randint(0, high=100, size=None, dtype=int)
    
#a)np.savetext Este comando guarda en un fichero .txt el contenido del array en formato ASCII

#- Guarda 5 variables en ficheros distintos

#-Comprueba que se han guardado

#-Recupera la información de los ficheros cargando el contenido con np.loadtxt

np.savetxt("3.4Prueba",v1)




"""

import matplotlib.pyplot as plt

#Escribe una f que muestre la trayectoria de un tiro parabólico
# v_0=40m/s,Theta=45ºy v_0=60m/s y theta=60º

"""
INSTRUCCIONES PRINCIPALES MATPLOTLIB

plt.plot(x,y) --> dibuja curva unida por lineas

plt.scatter( ) --> dibuja puntos independientes

plt.quiver (x_origen, y_origen, componente_x, componente_y)--> Para representar un vector

plt.meshgrid(x,y)--> crea retícula de posiciones x e y

plt.plot(x,y,'ro')--> dibuja punto rojo circular

plt.xlabel('x (m)') --> nombra al eje horizontal

plt.ylabel ( 'y (m)') --> nombra al eje vertical

plt.title ('Tiro parabólico ')--> Añade un título

plt.pause (0.05) --> Pausa y permite actualizar la figura

plt.show()--> muestra la figura


#Creamos funcion que acepte v_0 y theta
 
def TiroParabólico (v_0, theta):
    theta = np.radians(theta)
    
    t_f=2*v_0*np.sin(theta)/9.81
    
    #Vector de tiempo
    t=np.linspace(0,t_f,100)
    
    #Calculo posiciones:
    x=v_0*np.cos(theta)*t
    y=v_0*np.sin(theta)*t -0.5*9.81*t**2
    
    #Creamos figura
    plt.figure()
    
    for i in range(len(t)):
        plt.clf()
        
        
        #Trayectoria recorrida
        plt.plot(x[:i+1],y[:i+1])
    
        #Pos actual del proyectil
        plt.plot(x[i],y[i],'ro')
    
    #Nombres ejes y título
    plt.xlabel('x (m)')
    plt.ylabel('y (m)')
    plt.title("Tiro Parabólico")
    
    #Limites fijos de gráfico
    
    plt.xlim(0,max(x)*1.1)
    plt.ylim(0,max(y)*1.1)
    
    plt.pause(0.05)
    
    plt.show()
    
result1=TiroParabólico(40, 45)
TiroParabólico(60, 60)



#Usa 1 única figura pra representar en diff panales las siguientes funciones en [-2,2] empleando 100 datos equiespaciados

x=np.linspace(-2,2,100)

y1=np.exp(-x**2)
y2=np.exp(-(x/2)**2)
y3=np.exp(-(2*x)**2)

#Crea figura (fig) que contiene 4 paneles (ax) organizados en 2 filas y 2 columnas
fig, ax = plt.subplots(2,2)

#Ponemos cada figura en su cuadrante

ax[0,0].plot(x,y1)
ax[0,0].set_title("exp(-x^2)")

ax[0,1].plot(x,y2)
ax[0,1].set_title("exp(-(x/2)^2)")

ax[1,0].plot(x,y3)
ax[1,0].set_title("exp(-(2x)^2)")

#Para la 4ta funcion en escala log
ax[1,1].semilogy(x,y3)
ax[1,1].set_title("Escala logarítmica")

#Ajusta la separación entre paneles
plt.tight_layout()
#Ajusta separacion vertical
plt.subplots_adjust(hspace=0.6)


#4.3 Crea funcion dibujatriangul que como argumento tenga de entrada 3 vertices y devuelva fig con el triangulo dibujado

def dibujatriangul(A,B,C):

    #Coordenadas de vertices
    x=[A[0],B[0],C[0],A[0]]
    y=[A[1],B[1],C[1],A[1]]
    #Ponemos A al final para dibujar el vertice C-A
    
    #Crear figura
    
    fig, ax=plt.subplots()
    
    ax.plot(x,y,'ro-')
    #bo---> b=blue, o=circulo en cada punto, -:linea continua que una puntos
    
    ax.set_xlabel("x")
    ax.set_ylabel("y")
    ax.set_title("Triángulo")
    
    return fig

dibujatriangul((0,0),(3,4),(6,7))


#4.4 Crea dibujaMUC que dibuje la trayectoria de una part. conociendo w y r. 

def dibujaMUC (w,r):
    
    T=2*np.pi/abs(np.radians(w))
    t=np.linspace(0, T,100)
    
    #ESTOS VECTORES SON ARRAYS CALCULANDO LAS POSICIONES PARA t\in[0,2T]
    x=r*np.cos(np.radians(w)*t)
    y=r*np.sin(np.radians(w)*t)
    
    vx=-r*np.radians(w)*np.sin(np.radians(w)*t)
    vy=r*np.radians(w)*np.cos(np.radians(w)*t)
    
    #Creamos figura (fig) y el eje sobre el que la dibujamos (ax)
    fig, ax=plt.subplots()
    
    ax.plot(x,y)
    
    ax.quiver(
    x[::5], y[::5],
    vx[::5], vy[::5],
    #Para dibujar menos vectores, podríamos poner [::n] donde cogerías 1 de cada n vectores
    color="red",
    angles="xy",
    scale_units="xy",
    scale=0.025,
    width=0.008
    )
    
    ax.set_xlabel("x (m)")
    ax.set_ylabel("y (m)")
    
    ax.set_title("MCU")
    
    ax.set_aspect("equal")
    ax.grid()
    
    return fig

dibujaMUC(1,10)
plt.show()



#4.5 FUNCIÓN ENTRADA: r y w, y dibuje trayectoria en 3 dimensiones de una particula un MCU en el plano xy moviendose en el eje z con v_z cte

def dibujaMUC3D (r,w):
    
    w=np.radians(w)
    T=2*np.pi/np.abs(w)
    t=np.linspace(0, 3*T, 100)
    vz=random.randint(1, 100)
    
    #Vectores de posición
    
    x=r*np.cos(w*t)
    y=r*np.sin(w*t)
    z=vz*t
    
    #Vector velocidad
    vx=-r*np.radians(w)*np.sin(np.radians(w)*t)
    vy=r*np.radians(w)*np.cos(np.radians(w)*t)
    vz=np.full_like(t,vz)
    
    #Creamos fig
    #Para escribir en 3D se pone así p 
    fig, ax=plt.subplots(subplot_kw={"projection":"3d"})
    
    ax.plot(x,y,z)
    
    ax.quiver(
        x[::5], y[::5],z[::5],
        vx[::5],vy[::5],vz[::5],
        color="red",
        length=20,
        normalize=True
        )
    
    #ELEV ES LA ELACION DE LA CAMARA, AZIM ANGULO DE GIRO ALREDEDOR DE Z
    ax.view_init(elev=15,azim=30)
    
    ax.set_xlabel("x (m)")
    ax.set_ylabel("y (m)")
    ax.set_zlabel("z (m)")
    ax.set_title("MCU en plano xy con MRU en z")
    
    return fig

dibujaMUC3D(10,30)


#4.6 Tirpo Parabolaen 3D con 2 angulos de entrada

def TiroParabolico3D(theta,phi):
    
    theta=np.radians(theta)
    phi=np.radians(phi)
    
    v_0=random.randint(0,100)
    
    t_f=2*v_0*np.sin(theta)/9.81
    
    t=np.linspace(0, t_f, 100)
    
    #Vectores posicion
    
    x=v_0*np.cos(phi)*np.cos(theta)*t
    y=v_0*np.sin(phi)*np.cos(theta)*t
    z=v_0*np.sin(theta)*t-1/2*9.81*t**2
    
    fig, ax=plt.subplots(subplot_kw={"projection":"3d"})
    ax.plot(x,y,z)

    ax.quiver(
        x[::5],y[::5],z[::5],
        vx[::5], vy[::5], vz[::5],
        color="red",
        length=20
        )

    ax.set_xlabel("x (m)")
    ax.set_ylabel("y (m)")
    ax.set_zlabel("z (m)")
    ax.set_title("Tiro Parabólico en 3D")
    
    ax.view_init(elev=10,azim=90)

    return fig

TiroParabolico3D(10,10)    



#4.7 Usa meshgrid, crea retícula en el intervalo x [-1,1] e y [-2,2] emplea para eso un paso de malla valor 0.1. Crea matriz de 0 del tamaño de la retícula.
#Representa con wireframe la matriz de ceros creada sobre la retícula. Representa graficamente la superficie z=np.exp(-(x**2+y**2))

#4.7 Usando meshgrid, crea reticula en x [-1,1], y [-2,2]
#emplea paso de malla valor 0.1 . Crea m de 0 del tamaño de las matrices que definen la retícula
#Representa con wireframe la matriz de 0 sobre la retícula y la superficie z= e^{-x^2+y^2}

#Añadimos 0.1 al final para que valla haciendo pasos de 0.1
x=np.arange(-1,1.1,0.1)
y=np.arange(-2,2.1,0.1)

[Xm,Ym]=np.meshgrid(x,y)

#PARA CREAR MATRIZ/VECTOR DE 0'S
M=np.zeros(Xm.shape)

#Figura 3D
fig= plt.figure()

ax=fig.add_subplot(projection="3d")

ax.plot_wireframe(Xm,Ym,M)


#Representamos superficie Z

z= np.copy(M)

z=np.e**(-Xm**2-Ym**2)

ax.plot_wireframe(Xm,Ym,z, color="red")

plt.show()


#Genera 1000numeros con np.random.randn. Usa plt.hist para dibujar histograma de los numeros
#Separalos en 10 contenedores
#Crea diagrama de barras usando np.histogram y plt.bar
x=np.random.randn(1000)
    
#Creamos figura
plt.hist(x,bins=10)
plt.show()

#Crea diagrama barras con np.histogram y plt.bar
hist, bordes = np.histogram(x,10)

centros = (bordes[:-1] + bordes[1:])/2

#todos los bordes menos el último y todos menos el 1º
ancho= bordes[1]-bordes[0]

plt.bar(centros,hist,width=ancho)
plt.show()
    

#4.9 Crea func. my_poly_plot(n,x) que dibuje p(x)=x^k para k=1,...,n. Aplicalo en el intervalo x [-1,1]

def my_poly_plot(n,x):
    
    for k in range(n):
        plt.plot(x,x**k,label=f"x^{k}",color="red")
        
        plt.xlabel("x")
        plt.ylabel("p(x)")
        plt.legend()
        plt.grid()
        plt.show()
x=np.linspace(-1, 1,100)

my_poly_plot(6, x)


#4.10 Supon 3 puntos que forman esquinas de triangulo equilatero P1=(0,0), P2=(1/2, sqrt{3}/2), P3=1,0
#a) Crea función que genera un conj. de n puntos p_i, donde p_1=(0,0)
#Para cada p_{i+1} elige un vértice de los 3  con la misma probabilidad
#Calcula p_{i+1} como P_m entre P_i y el vertice elegido
import random as rn

def conj_puntosmedios(n):
    P1=np.array([0,0])
    P2=np.array([1/2,np.sqrt(3)/2])
    P3=np.array([1,0])
    
    P=[P1,P2,P3]
    
    p=np.zeros((n,2))
    p[0,0]=0 
    p[0,1]=0
    
    for i in range(1,n,1):
         P_random=P[rn.randrange(3)]
         p[i]=(p[i-1]+P_random)/2
    
    return p
t=conj_puntosmedios(10000)

#b) Dibuja los puntos generados en el plano

def DibujaPuntos (p):
    p=np.array(p)
    fig, ax= plt.subplots()
    
    ax.scatter(p[:,0], p[:, 1], s=1) #todas las x, todas las y
    
    ax.set_xlabel("x")
    ax.set_ylabel("y")
    ax.grid(True) #Activa cuadrícula: dibuja marcas en los ejes
    ax.set_aspect("equal") #Misma escala en ambos ejes
    plt.show()

DibujaPuntos(t)

#c) Prueba la función para n=100, n=1000 y n=10000

"""
#5 EJERCICIO FINAL APLICADO

"""
El fichero "precip.dat" es un fichero de texto plano que contiene 14 colunmas, la 1º se corresponde con el Año, de la 2º a la 13º los datos de precipitación de cada mes, la última Precipitación Total Anual
Las unidades vienen dadas en mm/mes o mm/año.

En precip.dat hay 2 tipos de errores:
    -La precipitación de uno de los meses es muy superior a la total. Esto ocurre en dos años
    -En otros 4 años, la suma total es diferente a la suma acumulada. A diferencia del caso a) la diff entre valores de los distintos meses no es muy grande
    
El objetivo es identificar los meses y años donde ocurren los errores y sustituirlo por el valor correcto. Para ello:
    
    1. Extrae las precipitaciones de cada uno de los meses. Asigna la precipitación total anual en un array unidimensional y el resto de las precipitaciones a una variable matricial
    2. Dibuja en una gráfica la evolución de la precipitación anual del mes de enero en los diferentes años
    3.Dibuja en una gráfica la evolución de la precipitación anual para cada uno de los meses, junto con el campo Precipitación Total Anual (PTA)
    4. Crea un script que realice las siguintes operaciones:
        a) Chequear para cada año, si la columna de precipitación total corresponde a la suma total de las precipitaciones de los meses. Si no fuera así, debe identificar el tipo de error encontrado:
            -Si es error a), se debe calcular el el valor correcto de precipitación para ese mes, considerando que el dato de PTA es correcto
            -Si es error b), considera que el dato de PTA es erroneo y sustituyelo
        b) El script debe incorporar la visualización por pantalla de los siguiente:
            1.Año donde se ha detectado el error
            2.Suma total mensual para ese año
            3.Dato de PTA de ese año
            4. si el error es de tipo a), el mes en el que se encuentra dicho error
        c) Además, el script debe crear un fichero de texto en el que se guarden los datos iniciales con los errores corregidos
"""

def EjercicioFinal1():
    
    #1
    with open ('precip.dat', 'r') as file:
        lineas=file.readlines() #lineas será una lista de líneas, si el archivo tiene 50 lineas, len(lineas) dará 50
        n=len(lineas)
        
    M_precip=np.zeros((n,14))
    meses_precip=np.zeros((n,13))
    TPA=np.zeros(n)
    enero_precip=np.zeros((n,2))
    for i in range(n):

        M_precip[i]=np.array(lineas[i].split(), dtype=float)
        for j in range (13):
            meses_precip[i][j]=M_precip[i][j]
            TPA[i]=M_precip[i][13]
    #2
    for i in range(n):
        for j in range(2):
            enero_precip[i][j]=meses_precip[i][j]
    
    fig1, ax=plt.subplots()
    
    ax.plot(enero_precip[:,0], enero_precip[:,1], marker="o")
    ax.set_xlabel("Año")
    ax.set_ylabel("Precipitaciones (mm/mes)")
    ax.set_title("Precipitaciones del mes de enero cada año")
    plt.show(fig1)
    
    #3
    mes_precip=np.zeros((n,2))
    
    for i in range(n):
        mes_precip[i][0]=M_precip[i][0]
        
    fig2, bx=plt.subplots()
    bx.set_xlabel("Año")
    bx.set_ylabel("Precipitaciones (mm/mes)")
    
    for a in range (1,14):
        for j in range (n):
            mes_precip[j][1]=M_precip[j][a]
        if (a<12):
            bx.plot(mes_precip[:,0],mes_precip[:,1],marker="o", label=f"Mes {a}")
        if(a==12):
            bx.plot(mes_precip[:,0],mes_precip[:,1],marker="o", label="TPA")

    bx.legend()
    plt.show()
            

        
"""
Esto dibujará 13 gráficas distintas viendo la evolución de cada mes por separado
    mes_precip=np.zeros((n,2))
    
    for i in range(n):
        mes_precip[i][0]=M_precip[i][0]
        
    for a in range(1,12):
        for j in range(n):
            mes_precip[j][1]=M_precip[j][a]
            
        
        fig2, bx=plt.subplots()
    
        bx.plot(mes_precip[:,0],mes_precip[:,1],marker="o")
        bx.set_xlabel("Año")
        bx.set_ylabel("Precipitaciones (mm/mes)")
        if (a<11):
            bx.set_title(f"Precipitaciones del mes: {a} en cada año")
        if (a==11):
            bx.set_title("Precipitaciones totales del año")
        
        else:
            raise ValueError("Algo ha ocurrido en el código. Lo sentimos")
        plt.show(fig2)
"""  
"""
    4. Crea un script que realice las siguintes operaciones:
        a) Chequear para cada año, si la columna de precipitación total corresponde a la suma total de las precipitaciones de los meses. Si no fuera así, debe identificar el tipo de error encontrado:
            -Si es error a), se debe calcular el el valor correcto de precipitación para ese mes, considerando que el dato de PTA es correcto
            -Si es error b), considera que el dato de PTA es erroneo y sustituyelo
        b) El script debe incorporar la visualización por pantalla de los siguiente:
            1.Año donde se ha detectado el error
            2.Suma total mensual para ese año
            3.Dato de PTA de ese año
            4. si el error es de tipo a), el mes en el que se encuentra dicho error
        c) Además, el script debe crear un fichero de texto en el que se guarden los datos iniciales con los errores corregidos
"""
#4
def ErroresTxt():
    with open ('precip.dat', 'r') as file:
        lineas=file.readlines() #lineas será una lista de líneas, si el archivo tiene 50 lineas, len(lineas) dará 50
        n=len(lineas)
        
    M_precip=np.zeros((n,14))
    meses_precip=np.zeros((n,13))
    TPA=np.zeros(n)

    for i in range(n):

        M_precip[i]=np.array(lineas[i].split(), dtype=float)
        for j in range (13):
            meses_precip[i][j]=M_precip[i][j]
            TPA[i]=M_precip[i][13]
    sumas_totales=np.zeros(n)
    
    for i in range(n):
        for j in range(1,13):
            
            sumas_totales[i]+=M_precip[i][j]
    n_b=0
    n_a=0
    for i in range(n):
        
        error_a=False
        
        if (sumas_totales[i]!=TPA[i]):
            
            print(f"Se ha detectado error en el año {M_precip[i][0]}")
            
            print(f"Suma total mensual para el año {M_precip[i][0]}: {sumas_totales[i]}.\n" 
                  f" Dato de TPA para el año {M_precip[i][0]}: {TPA[i]}")
            
            for k in range(1,13):
                if (M_precip[i][k]>=TPA[i] and n_a<2):
                    
                    sumas_totales[i]=sumas_totales[i]-M_precip[i][k]
                    M_precip[i][k]=TPA[i]-sumas_totales[i]
                    n_a+=1
                    error_a=True
                    
                    print(f"El mes con dato erroneo es el número {k} del año {M_precip[i][0]} ")
                    
            if(n_a<2 and n_b<4 and error_a==False):
                M_precip[i][13]=sumas_totales[i]
                n_b+=1
            elif(n_a>2 or n_b>4):
                raise ValueError("Cuidado, el archivo tiene más errores de los permitidos")
                
            

    np.savetxt("precip.dat",M_precip, fmt="%.2f")
            
                
                