import numpy as np

# cond=np.linalg.cond(A) #NÚMERO DE CONDICIÓN


#SISTEMA DIAGONAL

def sist_diag(M,b):
    i,j = np.indices (M.shape)
    
    if( np.any(M[(i!=j)]!=0)):
        raise ValueError("Matriz no diagonal")
    else:
        sol=np.zeros(b.shape)
        print("SOLUCIONES: \n")
        for i in range(M.shape[0]):
            for j in range (M.shape[1]):
                if(i==j):
                    if (M[i][j]==0):
                        sol[i]=np.nan
                    else:
                        sol[i]=b[i]/M[i][j]
                    
        return sol
    
#SIST. TRIANGULAR INFERIOR

def sist_triang_inf(L,b):
    b=np.asarray(b,dtype=float).reshape(-1)
    
    sol=np.zeros(b.shape)
    
    sol[0]=b[0]/L[0][0]
   
    
    for i in range(1,L.shape[0],1):
        suma=0
        for j in range (i):
            suma+= L[i][j]*sol[j]
        sol[i]=(b[i]-suma)/L[i][i]
        
    return sol

#SIST. TRIANGULAR SUPERIOR

#Para el empleo de esta función en otro archivo se ha de importa sist_triang_inf o todo el archivo
def sist_triang_sup1 (U,b):
    u = U[::-1,::-1]
    B = b[::-1]
    return sist_triang_inf(u,B)[::-1]

def sist_triang_sup2(U,b):
    sol = np.zeros(b.shape, dtype=float)
    sol[-1]=b[-1]/U[-1][-1]
    
    for i in range(U.shape[0]):
    
        suma=0
        
        for j in range (i):
            
            suma+=U[U.shape[0]-1-i][U.shape[0]-1-j]*sol[U.shape[0]-1-j]
            
        sol[U.shape[0]-1-i]=(b[U.shape[0]-1-i]-suma)/U[U.shape[0]-1-i][U.shape[0]-1-i]
        
    return sol


# CÓMO REALIZAR FACTORIZACIÓN LU

import scipy.linalg as scipy

def resolver_LU(A,b):

    P,L,U = scipy.lu(A)

    z = sist_triang_inf(L,P.T@b)

    x = sist_triang_sup1(U,z)

    return x, P, L, U


# MÉTODO DE JACOBI 

def Jacobi(A,b,x0,tol, nmax):
    
    A=np.array(A,dtype=float)
    b=np.array(b,dtype=float).reshape(-1)
    x=np.array(x0,dtype=float).reshape(-1)
    
    #Descomposición de A
    A_L=A-np.triu(A)
    A_U=A-np.tril(A)
    D=np.diag(np.diag(A))
    
    
    if np.any(np.diag(D)==0):
        raise ValueError("Elementos nulos en la diagonal")
        
    #Calculamos ahora esto para ahorrar calculos en el bucle
    D_inv=np.linalg.inv(D)
    #Matriz iteración
    T=np.linalg.inv(D)@(A_L+A_U)
    
    d=D_inv@b
    
    #c) Radio espectral
    autovals=np.linalg.eigvals(T)
    R=np.max(np.abs(autovals))
    
    if R>=1:
        print("\n-Radio espectral: ",R)
        print("Jacobi no tiene convergencia garantizada")
        return None,0,None
    
    
    
    for i in range(1,nmax+1):
        x_i=d -T@x
        
        #Error entre iteraciones
        norma=np.linalg.norm(x_i)
        
        if (norma==0):
            error= np.linalg.norm(x_i-x)
            
        else:
            error= np.linalg.norm(x_i-x)/norma
            
        if (error<tol):
            print("\n-Radio espectral: ",R)
            return x_i,i,error
        x=x_i.copy()
        
        
    print("\n-Radio espectral: ",R)   
    return x,nmax,error


# MÉTODO DE GAUSS-SEIDEL

def Gauss_Seidel(A,b,x0,tol,nmax):
  A = np.array(A, dtype=float)
  b = np.array(b, dtype=float).reshape(-1)
  x = np.array(x0, dtype=float).reshape(-1).copy()
  
  A_L=A-np.triu(A)
  A_U=A-np.tril(A)
  D=np.diag(np.diag(A))
  
  #Matriz triangular inf
  M=D+A_L
  
  
  #Matriz iteración
  B=-np.linalg.solve(M,A_U)
  d=np.linalg.solve(M,b)
  
  #Radio espectral y Convergencia
  R=np.max(np.abs(np.linalg.eigvals(B)))
  
  print("Radio Espectral: ", R)
  
  if R>=1:
      print("Gauss-Seidel NO converge desde cualquier x0")
      return None,0,None
  
  for k in range(1,nmax+1):
      
      x_k=B@x+d
      
      #ERROR RELATIVO
      
      norma=np.linalg.norm(x_k)
      
      if norma==0:
          error=np.linalg.norm(x_k-x)
      else:
          error=np.linalg.norm(x_k-x)/norma
          
      if (error<tol):
          return  x_k,k,error
      x=x_k.copy()
      
  return x,nmax,error


# MÉTODO DE JACOBI AMORTIGUADO

def Jacobi_amortiguado(A,b,x0,w,tol,nmax):

    A=np.array(A,dtype=float)
    b=np.array(b,dtype=float).reshape(-1)
    x=np.array(x0,dtype=float).reshape(-1)
    
    #Descomposición de A
    A_L=A-np.triu(A)
    A_U=A-np.tril(A)
    D=np.diag(np.diag(A))
    
    
    if np.any(np.diag(D)==0):
        raise ValueError("Elementos nulos en la diagonal")
        
    #Calculamos antes para ahorrarnos calculos en bucles
    D_inv = np.diag(1/np.diag(A))
    #Matriz iteración
    
    T = D_inv@(A_L+A_U)
    
    B = (1-w)*np.eye(len(A))-w*T
    d = w*(D_inv@b)
    
    #c) Radio espectral
    B=(1-w)*np.eye(len(A))-w*T
    autovals=np.linalg.eigvals(B)
    R=np.max(np.abs(autovals))
    
    if R>=1:
        print("Jacobi no tiene convergencia garantizada")
        return None,0,None,R
    
    for i in range(1,nmax+1):
        x_i=B@x+d
        
        #Error entre iteraciones
        norma=np.linalg.norm(x_i)
        
        if (norma==0):
            error= np.linalg.norm(x_i-x)
            
        else:
            error= np.linalg.norm(x_i-x)/norma
            
        if (error<tol):
            return x_i,i,error,R
        x=x_i.copy()
    return x,nmax,error, R

#MÉTODO DE GAUSS-SEIDEL AMORTIGUADO

def Gauss_Seidel_amortiguado(A,b,x0,w,tol,nmax):

  A = np.array(A, dtype=float)
  b = np.array(b, dtype=float).reshape(-1)
  x = np.array(x0, dtype=float).reshape(-1).copy()
  
  A_L=A-np.triu(A)
  A_U=A-np.tril(A)
  D=np.diag(np.diag(A))
  
  #Matriz triangular inf
  M=D+A_L
  


    
    
  #Matriz iteración amortiguada
  B=(1-w)*np.eye(len(A))-w*np.linalg.solve(M,A_U)
  
  d = w*np.linalg.solve(M,b)
  
  #Radio espectral y Convergencia
  R=np.max(np.abs(np.linalg.eigvals(B)))
  
  print("Radio Espectral: ", R)
  
  if R>=1:
      print("Gauss-Seidel NO converge desde cualquier x0")
      return None,0,None,R
  
  for k in range(1,nmax+1):
      
      x_k=B@x+d
      
      #ERROR RELATIVO
      
      norma=np.linalg.norm(x_k)
      
      if norma==0:
          error=np.linalg.norm(x_k-x)
      else:
          error=np.linalg.norm(x_k-x)/norma
          
      if (error<tol):
          return  x_k,k,error,R
      
      x=x_k.copy()
      
  return x,nmax,error,R

#RECUERDA QUE SI w=1 corresponden al método sin amortiguar
def Radios_Espectrales(A,cond,omega=None):

    A_L = np.tril(A,k=-1)
    A_U = np.triu(A,k=1)
    D = np.diag(np.diag(A))

    if cond=="Ja" or cond=="J":
        H = -np.linalg.solve(D,A_L+A_U)

    elif cond=="GSa" or cond=="GS":
        H = -np.linalg.solve(D+A_L,A_U)

    else:
        raise ValueError("Método incorrecto")

    autovalores = np.linalg.eigvals(H)

    if cond=="J" or cond=="GS":
        return np.max(np.abs(autovalores))

    R = np.zeros(len(omega))

    for i in range(len(omega)):
        R[i] = np.max(np.abs(1-omega[i]+omega[i]*autovalores))

    return R
        
        
        

#R_min=np.min(R)
#Índice del mínimo: i_min=np.argmin(R)
#w_optimo=omega[np.argmin(R)]
#omegas_convergentes=omega[R<1]
        
"""
Si nos pidiesen mirar el tiempo entre métodos, podríamos hacerlo de la siguiente manera:

import time

t0=time.perf_counter()
x,it,error=f3.Jacobi(A,b,x0,tol,nmax)
tf=time.perf_counter()

print(tf-t0)

"""

"""
Para comparar los métodos en diagrama de barras se haría de la siguiente manera:
    
metodos = ["J","GS","Ja","GSa"]
IT = [it_J,it_GS,it_Ja,it_GSa]

fig,ax = plt.subplots()
ax.bar(metodos,IT)
ax.set_ylabel("Iteraciones")
plt.show()

"""
 
"""
Si nos piden método de Richarlison, copiamos Jacobi amortiguado y cambiamos la construcción de B y d

B = np.eye(len(A))-w*A
d = w*b

"""

"""
Para evitar ceros en una diagonal con PLU
x,P,L,U = f3.resolver_LU(A,b)

A2 = P.T@A
b2 = P.T@b

x_J,it,error = f3.Jacobi(A2,b2,x0,tol,nmax)

"""