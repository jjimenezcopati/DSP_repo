# -*- coding: utf-8 -*-
"""
Created on Wed Apr 22 09:08:32 2026

@author: juani
"""

#   Paquetes de python
import numpy as np
import matplotlib.pyplot as plt
import math

def mi_funcion_sen(vmax, dc, ff, ph, nn, fs, noise):
    
#   Expreso en array de tiempo de muestreo por comodidad
    ts = 1/fs
    tt = np.arange(nn) * ts
    
#   Defino y devuelvo la función
    xx = dc + vmax * np.sin( 2 * np.pi * ff * tt+ ph ) + noise
    return tt, xx

def mi_dft(xx):
    
#   Obtengo dimensiones del nro de muestras y preparo dimensiones de 
#   x[n] para posterior producto matricial
    N = len(xx)
    xx = xx.reshape(1,N)

#   Preparo dimensiones de k y n para armar matriz de base ortogonal
    k = np.arange(N)
    k = k.reshape(N,1)
    
    n = np.arange(N)
    n = n.reshape(1,N)
    
#   Armo la matriz de base ortogonal de la DFT
    mat_k = np.e**(-2j*np.pi*k*n/N)
    
#   Devuelvo el producto matricial entre x[n] y base ortogonal 
    return np.dot(xx,mat_k).reshape(N,1)

def mi_cuantizacion(B, VFS, xx):
    
    q = VFS/2**B
    return np.clip(np.round(xx/q)*q , -VFS/2 , VFS/2)

#   Parámetros de la señal
ff = 1e3
vmax=math.sqrt(2)
ph=0
dc=0
sigma=0.1   # Potencia = sigma**2

#   Parámetros del conversor
fs=100e3
N=100
B=4
VFS=4
q = VFS/2**B

#   Ruido
ruido = np.random.normal(0, sigma, size=N)

tt, xx = mi_funcion_sen( vmax = vmax, dc = dc, ff = ff, ph=ph, nn = N, fs = fs, noise = ruido)

xx_q = mi_cuantizacion(B, VFS, xx)


plt.figure(figsize=(10,6))


plt.subplot(2,1,1)
plt.xlim(0, 2/ff)
# Señal original (continua)
plt.plot(tt, xx, "r.:",label="Señal analógica", alpha=0.7)


# Señal cuantizada (ADC → escalonada)
plt.step(tt, xx_q, where='post', label="Cuantizada (ZOH)", linewidth=2)

plt.xlabel("Tiempo [s]")
plt.ylabel("Amplitud")
plt.grid()
plt.legend()

plt.subplot(2,1,2)
plt.xlim(0, 2/ff)
xx_err = xx - xx_q

plt.plot(tt, xx_err, label="Error", alpha=0.7)
plt.xlabel("Tiempo [s]")
plt.ylabel("Amplitud")
plt.grid()
plt.legend()

# --- AUTOCORRELACIÓN ---
xx_err = xx_err - np.mean(xx_err)

N = len(xx_err)
R = np.correlate(xx_err, xx_err, mode='full') / N
lags = np.arange(-N+1, N)

# --- FFT DE LA AUTOCORRELACIÓN ---
S = mi_dft(R)   #También funciona con función 

S_mag = np.abs(S)

# eje de frecuencia
f = np.arange(0,(fs*2)-fs/N, step=fs/N)#np.fft.fftfreq(len(R), d=1/fs)RECONTRA CHECKEAR

# solo frecuencias positivas
idx = f >= 0

# --- PLOT ---
plt.figure(figsize=(10,8))

# Autocorrelación
plt.subplot(2,1,1)
plt.stem(lags, R, basefmt=" ")
plt.title("Autocorrelación normalizada del error")
plt.xlabel("Lag")
plt.ylabel("R_e[k]")
plt.grid()
plt.xlim(-N, N)

# PSD (FFT de autocorrelación)
plt.subplot(2,1,2)
plt.plot(f, S_mag)
plt.title("FFT de la autocorrelación (PSD del error)")
plt.xlabel("Frecuencia [Hz]")
plt.ylabel("Magnitud")
plt.grid()

plt.tight_layout()
plt.show()












