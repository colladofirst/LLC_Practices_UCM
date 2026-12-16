import numpy as np
import matplotlib.pyplot as plt
"""
Dado el siguiente sist. ¿está mal condicionado el sist?
¿Es singular o casi la matriz del sist?
"""

b=np.array([-5,1,2,3])

A=np.array([[3,-1,0,-1],
            [-1,7,-1,4],
            [2,-1,11,-1],
            [-3,1,-1,11]])

k=np.linalg.cond(A)

det=np.linalg.det(A)

rango=np.linalg.matrix_rank(A)

print(f"El número de condición es: k={k:.2f}")
print(f"Determinante: {det:.2f}")
print(f"Rango: {rango}")

"""
Obten la solución del sist. mediante Jacobi. A continuación,
Resuelve el sist. usando Jacobi amortiguado (w=0.2). Emplea tol=10e-5
y tomar como x0=[1,1,1,1]. Indica el n de iteraciones necesarios
"""

def Jacobi(A,b,x0,tol, nmax):
    
    A=np.array(A,dtype=float)
    b=np.array(b,dtype=float)
    x=np.array(x0,dtype=float)
    
    #Descomposición de A
    A_L=A-np.triu(A)
    A_U=A-np.tril(A)
    D=np.diag(np.diag(A))
    
    
    if np.any(np.diag(D)==0):
        raise ValueError("Elementos nulos en la diagonal")
        
    #Matriz iteración
    T=np.linalg.inv(D)@(A_L+A_U)
    
    #c) Radio espectral
    autovals=np.linalg.eigvals(T)
    R=np.max(np.abs(autovals))
    
    if R>=1:
        print("\n-Radio espectral: ",R)
        print("Jacobi no tiene convergencia garantizada")
        return None,0,None
    
    error_string=[0,0]
    for i in range(1,nmax+1):
        x_i=np.linalg.inv(D)@b -T@x
        
        #Error entre iteraciones
        norma=np.linalg.norm(x_i)
        
        if (error_string[i]==0):
            error_string.append(np.linalg.norm(x_i-x))
            
        else:
            error_string.append(np.linalg.norm(x_i-x)/norma)
            
        if (error_string[i]<tol):
            print("\n-Radio espectral: ",R)
            return x_i,i,error_string
        x=x_i.copy()
        
        
    print("\n-Radio espectral: ",R)   
    return x,nmax,error_string



def Jacobi_amortiguado(A,b,x0,w,tol,nmax):

    A=np.array(A,dtype=float)
    b=np.array(b,dtype=float)
    x=np.array(x0,dtype=float)
    
    #Descomposición de A
    A_L=A-np.triu(A)
    A_U=A-np.tril(A)
    D=np.diag(np.diag(A))
    
    
    if np.any(np.diag(D)==0):
        raise ValueError("Elementos nulos en la diagonal")
        
    #Matriz iteración
    T=np.linalg.inv(D)@(A_L+A_U)
    
    #c) Radio espectral
    B=(1-w)*np.eye(len(A))-w*T
    autovals=np.linalg.eigvals(B)
    R=np.max(np.abs(autovals))
    
    if R>=1:
        print("Jacobi no tiene convergencia garantizada")
        return None,0,None,R
    
    error_string=[0,0]
    
    for i in range(1,nmax+1):
        x_i=(1-w)*x+w*(np.linalg.solve(D,b)-T@x)
        
        #Error entre iteraciones
        norma=np.linalg.norm(x_i)
        
        if (error_string[i]==0):
            error_string.append(np.linalg.norm(x_i-x))
            #error= np.linalg.norm(x_i-x)
            
        else:
            error_string.append(np.linalg.norm(x_i-x)/norma)
            #error= np.linalg.norm(x_i-x)/norma
            
        if (error_string[i]<tol):
            return x_i,i,error_string,R
        x=x_i.copy()
        
    return x,nmax,error_string, R

x0=np.array([1,1,1,1])

x_J,iter_J,error_J=Jacobi(A,b,x0,10e-5,5000)

x_JA,iter_JA,error_JA,R_JA=Jacobi_amortiguado(A,b,x0,0.2,10e-5,5000)

print(f"\nIteraciones empleadas con Jacobi: {iter_J}\nIteraciones empleadas con Jacobi amortiguado: {iter_JA}")


"""
Representa el error cometido en función del número de iteraciones para ambos modelo
Presentar el resultado en un único gráfico, con escala log en Y
etiquetando ambos ejes y mostrando una leyenda
"""

iter_J_string=np.arange(1,len(error_J)+1)
iter_JA_string=np.arange(1,len(error_JA)+1)

E_J=np.log(error_J[error_J>0])
E_JA=np.log(error_JA[error_J>0])

fig,ax=plt.subplots()

ax.set_title("Errores en función del numero de iteraciones")
ax.set_xlabel("n iteraciones")
ax.set_ylabel("log(Error)")

ax.plot(iter_J_string,E_J,color="red",label="Método Jacobi")
ax.plot(iter_JA_string,E_JA,color="purple",label="Método Jacobi Amortiguado")

ax.grid()
ax.legend()