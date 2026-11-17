import numpy as np
import matplotlib.pyplot as plt

"""
#1. Dado el sistema Ax=B

#a) Calcula el número de condición de matriz A para los valores de a

a= np.array([0.4,0.49,0.499])
for i in range (a.shape[0]):
    A=np.array([[4,1],
                [2,a[i]]])
    
    cond=np.linalg.cond(A)
    
    print(f"a = {a[i]}, número de condición = {cond: .4f}")


#Resuelve el sist. usando np.linagl.solve

B=np.array([6,-1])

for i in range(a.shape[0]):
   A=np.array([[4,1],
               [2,a[i]]])
   solucion =np.linalg.solve(A,B)
   print(f"\n a={a}, \n x1={solucion[0]:.2f} \t x2= {solucion[1]:.2f}")
   


#2. SISTEMAS DIAGONALES
#Crea función que calcule la solución de ecuaciones diagonales
#Entrada: M diagonal (nxn), y vector columa (nx1)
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
                    print(f"x{i}= {sol[i]:.2f} \n")
        return sol

A=np.array([[2,0,0],
            [0,4,0],
            [0,0,-1]])

b=np.array([4,8,-2])

sol_AB=sist_diag(A, b)
         
"""
#3. SISTEMA TRIANGULAR INFERIOR
#Escribe funcion que calcule la solución de un sist. triangular inferior
#Entadas: M triangular superior (nxn), vector columa (nx1)
#Salida: vector con soluciones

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

"""
L=np.array([[1,0,0],
            [2,3,0],
            [4,-1,2]])
b=np.array([5,9,1])

sol_LB=sist_triang_inf(L, b)
"""

#4. SISTEMA TRAINGULAR SUPERIOR

def sist_triang_sup1 (U,b):
    u=np.zeros_like(U)
    B=np.zeros_like(b)
    
    for i in range (u.shape[0]):
        B[i]=b[u.shape[0]-1-i]
        for j in range (u.shape[1]):
            u[i][j]=U[u.shape[0]-1-i][u.shape[1]-1-j]
            
    sol=sist_triang_inf(u,B)
    return sol[::-1]

def sist_triang_sup2(U,b):
    sol = np.zeros(b.shape, dtype=float)
    sol[-1]=b[-1]/U[-1][-1]
    
    for i in range(U.shape[0]):
    
        suma=0
        
        for j in range (i):
            
            suma+=U[U.shape[0]-1-i][U.shape[0]-1-j]*sol[U.shape[0]-1-j]
            
            sol[U.shape[0]-1-i]=(b[U.shape[0]-1-i]-suma)/U[U.shape[0]-1-i][U.shape[0]-1-i]
        
    return sol
"""        
U=np.array([[2,-1,1],
            [0,3,2],
            [0,0,4]])
b=np.array([5,4,8])

sol_UB1= sist_triang_sup1(U, b)
sol_UB2= sist_triang_sup2(U,b)
print(sol_UB1,"\n", sol_UB2)

# FACTORIZACION LU
"""
import scipy.linalg as scipy
"""
A = np.array([[3, 3, -2, 1],
              [0, 2, -1, 0],
              [-2, 1, 5, -4],
              [2, 0, -1, 2]], dtype=float)

b = np.array([13, 3, 1, 5], dtype=float)

# Factorización LU
P, L, U = scipy.lu(A)

# Lz = P^T b
B = P.T @ b
z = sist_triang_inf(L, B)

# Ux = z
x = sist_triang_sup1(U, z)

print("MÉTODO DE FACTORIZACIÓN LU")
print("Solución:", x)

# Comprobación
print("Ax =", A @ x)
print("b =", b)

#6 MÉTODO DE JACOBI
"""
#a) Escribe programa que resuelva sist. eq Ax=b de dim arbitraria con método de Jacobi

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
    
    for i in range(1,nmax+1):
        x_i=np.linalg.inv(D)@b -T@x
        
        #Error entre iteraciones
        error=np.linalg.norm(x_i)
        
        if (error==0):
            error= np.linalg.norm(x_i-x)
            
        else:
            error= np.linalg.norm(x_i-x)/error
            
        if (error<tol):
            print("\n-Radio espectral: ",R)
            return x_i,i,error
        x=x_i.copy()
        
        
    print("\n-Radio espectral: ",R)   
    return x,nmax,error
"""
#b) Aplica el metodo para el siguiente sist. y tol

A = np.array([[3, 1, 1],
              [2, 5, 1],
              [-1, 1, 3]])

b = np.array([4, -1, 4])
x0 = np.zeros(3)

x, iteraciones, error = Jacobi(A, b, x0, 1e-3, 1000)

print("\nMÉTODO DE JACOBI: \n")
print("Solución:", x)
print("Iteraciones:", iteraciones)
print("Error relativo:", error)


#c) 
A = np.array([[2, -2, 0],
              [2, 3, -1],
              [-5, 0, 2]])

b = np.array([4, -1, 4])
x0 = np.zeros(3)

x, iteraciones, error = Jacobi(A, b, x0, 1e-3, 1000)



#d) Ejecuta jacobi de manera elemento a elemento

def Jacobi_simple(A,b,x0,tol,nmax):
    n=A.shape[0]
    x=np.array(x0,dtype=float).copy()
    
    if (np.any(np.diag(A)==0)):
        raise ValueError("Hay ceros en la diagonal")
        
    for i in range (1,nmax+1):
        sol=np.zeros(n)
        
        for j in range(n):
            suma=0
            
            for k in range(n):
                if j!=k:
                    suma+= A[j][k]*x[k]
            
            sol[j]=(b[j]-suma)/A[j][j]
        #ERROR RELATIVO
        if np.linalg.norm(sol)==0:
            error=np.linalg.norm(sol-x)
            
        else:
            error=np.linalg.norm(sol-x)/np.linalg.norm(sol)
            
        if error<tol:
            return sol,i,error
        
        x=sol.copy()
        
    return x,nmax,error
            

# Sistema del apartado b)
A = np.array([[3, 1, 1],
              [2, 5, 1],
              [-1, 1, 3]])

b = np.array([4, -1, 4])
x0 = np.zeros(3)

x, iteraciones, error = Jacobi_simple(A, b, x0, 1e-3, 1000)

print("Solución:", x)
print("Iteraciones:", iteraciones)
print("Error relativo:", error)




#7. MÉTODO DE GAUSS-SEIDEL

def Gauss_Seidel(A,b,x0,tol,nmax):
  A = np.array(A, dtype=float)
  b = np.array(b, dtype=float)
  x = np.array(x0, dtype=float).copy()
  
  A_L=A-np.triu(A)
  A_U=A-np.tril(A)
  D=np.diag(np.diag(A))
  
  #Matriz triangular inf
  M=D+A_L
  
  
  #Matriz iteración
  B=-np.linalg.solve(M,A_U)
  
  #Radio espectral y Convergencia
  R=np.max(np.abs(np.linalg.eigvals(B)))
  
  print("Radio Espectral: ", R)
  
  if R>=1:
      print("Gauss-Seidel NO converge desde cualquier x0")
      return None,0,None
  
  for k in range(1,nmax+1):
      
      x_k=np.linalg.solve(M,b-A_U@x)
      
      #ERROR RELATIVO
      
      norma=np.linalg.norm(x_k)
      
      if norma==0:
          error=np.linalg.norm(x_k)
      else:
          error=np.linalg.norm(x_k-x)
          
      if (error<tol):
          return  x_k,k,error
      x=x_k.copy()
      
  return x,nmax,error


#b) Ejecuta Gauss-Seidel para el siguiente sist. y tol

A = np.array([[3, 1, 1],
              [2, 5, 1],
              [-1, 1, 3]], dtype=float)

b = np.array([4, -1, 4], dtype=float)
x0 = np.zeros(3)

x, it, error = Gauss_Seidel(A, b, x0, 1e-3, 1000)

print("Solución:", x)
print("Iteraciones:", it)
print("Error relativo:", error)



#c) Programa Gauss-Seidel para elemento a elemento

def Gauss_Seidel_simple(A,b,x0,tol,nmax):
    
    n=A.shape[0]
    
    x=np.array(x0,dtype=float).copy()

    if np.any(np.diag(A)==0):
        raise ValueError("Hay ceros en la diagonal")
        
    for k in range(1,nmax+1):
        
        x1=x.copy()
        
        #Calculamos cada incógnita
        for i in range(n):
            suma=0
            
            for j in range(n):
                
                if i!=j:
                    suma+=A[i,j]*x[j]
                    
            x[i]=(b[i]-suma)/A[i,i]
            
        #ERROR RELATIVO
        sigma=np.linalg.norm(x)
        
        if sigma==0:
            error=np.linalg.norm(x-x1)
            
        else:
            error=np.linalg.norm(x-x1)/sigma
            
        if error<tol:
            return x,k,error
        
    return x, nmax, error
        
# Sistema del ejercicio 6.b
A = np.array([[3, 1, 1],
              [2, 5, 1],
              [-1, 1, 3]], dtype=float)

b = np.array([4, -1, 4], dtype=float)

x0 = np.zeros(3)

x, iteraciones, error = Gauss_Seidel_simple(
    A, b, x0, 1e-3, 1000
)

print("Solución:", x)
print("Iteraciones:", iteraciones)
print("Error relativo:", error)



# 8. AMORTIGUAMIENTO

#a) Escribe 2 funciones con las versiones amortiguadas de Jacobi y Gauss-Seidel
"""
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
    
    for i in range(1,nmax+1):
        x_i=(1-w)*x+w*(np.linalg.solve(D,b)-T@x)
        
        #Error entre iteraciones
        error=np.linalg.norm(x_i)
        
        if (error==0):
            error= np.linalg.norm(x_i-x)
            
        else:
            error= np.linalg.norm(x_i-x)/error
            
        if (error<tol):
            return x_i,i,error,R
        x=x_i.copy()
        
    return x,nmax,error, R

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
  
  #Radio espectral y Convergencia
  R=np.max(np.abs(np.linalg.eigvals(B)))
  
  print("Radio Espectral: ", R)
  
  if R>=1:
      print("Gauss-Seidel NO converge desde cualquier x0")
      return None,0,None,R
  
  for k in range(1,nmax+1):
      
      x_GS=np.linalg.solve(M,b-A_U@x)
      x_k=(1-w)*x+w*x_GS
      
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
"""
#b) Aplica Jacobi amortiguado a sist. 6c) con tolerancia y peso dados. ¿Converge?

A = np.array([[2, -2, 0],
              [2, 3, -1],
              [-5, 0, 2]])

b = np.array([4, -1, 4])
x0 = np.zeros(3)

x, iteraciones, error = Jacobi_amortiguado(A, b, x0,0.9, 1e-3, 1000)

print(f"\n-Sol: {x}, \n-Iteraciones: {iteraciones},\n-Error Relativo: {error}. \n")

#c) Si w=1.1, cual es el R espectral

x, iteraciones, error = Jacobi_amortiguado(A, b, x0,1.1, 1e-3, 1000)

print(f"\n-Sol: {x}, \n-Iteraciones: {iteraciones},\n-Error Relativo: {error}. \n")



#9. RESUELVE SIST. GIGANTESCO CON LU Y JACOBI VIENDO EL TIEMPO DE AMBOS PROCESOS


n=2000
A=np.diag(np.ones(n)*4)+np.diag(np.ones(n-1)*-1,1)+np.diag(np.ones(n-1)*-1,-1)
b=np.ones([n,1])

import time
#TIEMPO DE PLU

t0=time.time()
P,L,U= scipy.lu(A)
Pb=P.T@b
z = sist_triang_inf(L,P.T@b)
x_lu=sist_triang_sup2(U,z)
t_lu=time.time()-t0
print(f"TiempoLUdirecto: {t_lu:.5f}segundos")

#TIEMPO DE JACOBI

t0=time.perf_counter()
x0=np.zeros(A.shape[0])

sol,iteraciones,error=Jacobi(A,b,x0,1e-3,10000)

t1=time.perf_counter()

print(f"Tiempo Jacobi: {t1-t0: .5f} s")

"""

#10. APLICACION A LEY DE KIRCHOFF

#a) Define el sist., haya sus sulociones con 1 linea de codigo y argumenta si el sist. está bien o mal condicionado

A = np.array([
    [1, -1, -1,   0,   0,  0],
    [0,  0,  1,  -1,  -1,  0],
    [0,  1,  0,   0,   1, -1],
    [0,  0,  5,  70,   0,  0],
    [0, 25, -5,   0, -10,  0],
    [0,  0,  0, -70,  10,  8]
], dtype=float)

b = np.array([0, 0, 0, 180, 0, 0], dtype=float)

# Resolver el sistema
sol = np.linalg.solve(A, b)

# Número de condición (norma 2)
condicion = np.linalg.cond(A)

for i in range(len(sol)):
    print(f"i{i+1} = {sol[i]:.6f} A")

print(f"Número de condición: {condicion:.6f}")

"""
"""
"""
El número de condición del sistema, calculado con la norma 2, es k_2=148.87. 
Este valor es considerablemente superior al valor óptimo k_2(A)=1, por lo que
el sistema presenta cierta sensibilidad a las perturbaciones de los datos. 
No puede considerarse especialmente bien condicionado, aunque tampoco está tan mal 
condicionado como para comprometer su resolución en doble precisión
"""
"""
"""

#b) Utilizando una versión permutada de PLU, usando P^TA como matriz sist. y P^Tb matriz resultado.
#Calcula radio espectral de Jacobi e indica si tiene sentido hacer esto

P,L,U=scipy.lu(A)

M=P.T@A
B=P.T@b

sol,iteraciones,error=Jacobi(M,B,np.zeros(M.shape[0]),1e-3,1000)

"""
"""
"""
No tiene sentido emplear Jacobi para el calculo de las intensidades pues no converge para el sist, P^TAx=P^Tb
"""
"""
"""

#c) Aplica el mismo procedimiento pero con Jacobi amortiguado (w=0.1, tol 1e-5). Indica nº iteraciones

sol,iteraciones,error,R=Jacobi_amortiguado(M,B,np.zeros(M.shape[0]),0.1,1e-5,10000)

print("\nKIRCHOFF  JACOBI\n")
print(f"\n-Iteraciones: {iteraciones}")

#d) Emplea Gauss-Seidel amortiguado (w=0.2, tol=1e-5). Indica iteraciones

sol, iteraciones,error,R=Gauss_Seidel_amortiguado(M, B, np.zeros(M.shape[0]), 0.2, 1e-5, 100000)

print("\nKIRCHOFF  GAUSS-SEIDEL\n")
print(f"\n-Iteraciones: {iteraciones}")


"""
"""
"""
La resolución del sistema es más farovable por el método de Gauss-Seidel antes que por el de Jacobi,
ya que para Gauss-Seidel método converge en tan solo 89 operaciones, mientras que con Jacobí se necesitan 2333 iteraciones.
Es decir, Gauss-Seidel necesita aproximadamente 26.2 iteraciones menos que Jacobi para este caso
"""
"""
"""

#e) Dibuja el radio espectral de los mét. amortiguados en función de la misma M y distintos w. ¿Ha sido razonable la elección de w?

fig, ax=plt.subplots(1,2)

omega=np.linspace(0, 1,1000)

R_J=[]
R_GS=[]

for i in range(len(omega)):
    sol_j,iteraciones_j,error_j, r_j=Jacobi_amortiguado(M,B,np.zeros(M.shape[0]),omega[i],1e-5,10000)
    sol_gs,iteraciones_gs,error_gs, r_gs=Gauss_Seidel_amortiguado(M,B,np.zeros(M.shape[0]),omega[i],1e-5,10000)
    
    R_J.append(r_j)
    R_GS.append(r_gs)
    
    
ax[0].set_title("Evolución R en método \n de Jacobi")
ax[1].set_title("Evolución R en método \n de Gauss-Seidel")
ax[0].set_xlabel("$\omega$")
ax[1].set_xlabel("$\omega$")
ax[0].set_ylabel("R")
ax[1].set_ylabel("R")
ax[0].axhline(1, color="red", linestyle="--")
ax[1].axhline(1, color="red", linestyle="--")
ax[0].plot(omega,R_J)
ax[1].plot(omega,R_GS)



#11. EJERCICIO EXTRA TENSIONES CUERDAS

A=np.array([[-1,0,0,1,0,0.5,0,0,0,0],
            [0,1,0,0,0,np.sqrt(3)/2,0,0,0,0],
            [0,0,0,-1,1,0,-0.5,0.5,0,0],
            [0,0,0,0,0,0,np.sqrt(3)/2,np.sqrt(3)/2,0,0],
            [0,0,0,0,-1,0,0,0,-0.5,0],
            [0,0,1,0,0,0,0,0,np.sqrt(3)/2,0],
            [0,0,0,0,0,-0.5,0.5,0,0,1],
            [0,0,0,0,0,-np.sqrt(3)/2,-np.sqrt(3)/2,0,0,0],
            [0,0,0,0,0,0,0,-0.5,0.5,-1],
            [0,0,0,0,0,0,0,-np.sqrt(3)/2,-np.sqrt(3)/2,0]])

b=np.array([0,0,0,0,0,0,0,500,-250,0])

#b) Descomposición LU

P,L,U=scipy.lu(A)

Pb=P.T@b
z = sist_triang_inf(L,P.T@b)
x_lu=sist_triang_sup2(U,z)

for i in range(x_lu.shape[0]):
    print(f"Solución {i+1}: {x_lu[i]: .3f} \n")
    
#c) Representar evolución del radio espectral en función del peso para el método de Jacobi. Hay que usar P.

M=P.T@A
B=P.T@b

fig, ax=plt.subplots()

omega=np.linspace(0,1,1000)

R_J=[]

for i in range(omega.shape[0]):
    _,_,_,r_j = Jacobi_amortiguado(M, B, np.zeros(M.shape[0]), omega[i], 1e-5, 10000)
    
    R_J.append(r_j)
    
ax.set_title("Evolución de R en método de Jacobi ")
ax.set_xlabel("$\omega$")
ax.set_ylabel("R")

ax.plot(omega,R_J)


#d) Resolver el sist. con Jacobi amortiguado (w=0.3 tol=1)

sol_J,iteraciones_J,error_J,R_J=Jacobi_amortiguado(M,B,np.zeros(M.shape[0]),0.3,1,10000)


