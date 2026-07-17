#!/usr/bin/env python
# coding: utf-8

# In[1]:


import matplotlib.pyplot as plt
import numpy as np
import pandas as pd


# In[18]:


#El código simula un proceso estocástico de dos estados 0→1, 
#donde en cada intervalo dt hay una probabilidad dt de saltar al estado 1,
#y una vez que ocurre el salto el sistema permanece allí.
import pandas as pd
dt=0.001
t=0
tmax=5
x=0
xarr=[0]
tarr=[0]
lamb=1
while t<tmax:
    r=np.random.rand()
    if r<lamb*dt:
        x=1
    t+=dt
    xarr.append(x)
    tarr.append(t)


# In[20]:


plt.plot(tarr,xarr)
plt.xlabel("Tiempo $t$")
plt.ylabel("Estado $X(t)$")


# In[21]:


#es exactamente el mismo código de arriba, pero para muchas simulaciones de bombillas
dt=0.001
tmax=5
lamb=1
ncells=1000
dataarray=[]
for n in range(ncells):
    t=0
    x=0
    while t<tmax:
        r=np.random.rand()
        if r<lamb*dt:
            x=1
        t+=dt
        dataarray.append([n,t,x])


# In[22]:


df=pd.DataFrame(dataarray,columns=['Cell','Time','State'])


# In[24]:


for cell in df.Cell.unique()[:10]:
    dfcell=df[df.Cell==cell]
    plt.plot(dfcell.Time,dfcell.State)
    plt.xlabel("Tiempo $t$")
plt.ylabel("Estado $X(t)$")


# In[29]:


meanarray=[]
#con este código podremos ver el promedio de bombillas apagadas si tenemos 1000 bombillas
for time in df.Time.unique():
    dft=df[df.Time==time]
    mn=np.mean(dft.State)
    meanarray.append(mn)
plt.plot(df.Time.unique(),meanarray)
plt.xlabel("Tiempo $t$")
plt.ylabel("Porcentaje de bombillas apagadas$")
plt.plot(df.Time.unique(), 1-np.exp(-lamb*df.Time.unique()))


# In[37]:


#Este código simula 1000 tiempos de salto del proceso 0→1. Para cadabombilla
#empieza en x=0 y avanza en pasos dt hasta que ocurre el salto con probabilidad λdt;
#guarda el tiempo en que llegó al estado 1. Luego crea un DataFrame 
#con la célula y su tiempo de transición. Es decir, estudiamos el tiempo en que murió
#cada foco en particular
lamb=32
ncells=10000
dataarray=[]
for n in range(ncells):
    t=0
    x=0
    r=np.random.rand()
    tr=-(1/lamb)*np.log(r)

    dataarray.append([n,tr])
df=pd.DataFrame(dataarray,columns=['Cell','Time'])    


# In[38]:


plt.hist(df.Time,bins=50,density=True);
tarray=np.linspace(0,0.5,500)
plt.plot(tarray,lamb*np.exp(-lamb*tarray))
plt.xlabel("intervalos de tiempo $t$")
plt.ylabel("Cantidad de focos muertos a ese instante")

