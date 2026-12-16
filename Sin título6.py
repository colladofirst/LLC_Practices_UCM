import numpy as np
import FUNCIONES5_LCC as f5

def f(t):
    return np.exp(-t)

I_anlt=1-np.exp(-1)

n_T=np.arange(1,1001,1)
n_S13=np.arange(2,62,2)
n_S38=np.arange(3,105,3)

for n in n_T:
    
    I_T=f5.Integral_Extendida(f, 0, 1, n, "T")
    
    if (np.abs(I_anlt-I_T)<=1e-6):
        n_minT=n
        break
    
for n in n_S13:
    I_S13=f5.Integral_Extendida(f, 0, 1, n, "S13")
    
    if(np.abs(I_anlt-I_S13)<=1e-6):
        n_minS13=n
        break

for n in n_S38:
    I_S38=f5.Integral_Extendida(f, 0, 1, n, "S38")
    
    if (np.abs(I_anlt-I_S38)<=1e-6):
        n_minS38=n
        break

print(n_minT,n_minS13,n_minS38)

ns=np.array([4,8,16,32,64,128])

err=[]

for n in ns:
    I_T=f5.Integral_Extendida(f, 0, 1, n, "T")
    
    err.append(np.abs((I_anlt-I_T)/I_anlt))
    
err=np.array(err)

P=np.polyfit(np.log(1/ns), np.log(err),1)

print(f"La pendiente es {P[0]:.5f} ")


err_S13=[]

for n in ns:
    I_S13=f5.Integral_Extendida(f, 0, 1, n, "S13")
    err_S13.append(np.abs((I_anlt-I_S13)/I_anlt))
    
err_S13=np.array(err_S13)

P_S13=np.polyfit(np.log(1/ns), np.log(err_S13), 1)


print(f"La pendiente es {P_S13[0]:.5f} ")