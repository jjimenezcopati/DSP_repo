# -*- coding: utf-8 -*-
"""
Created on Thu Mar 26 11:17:28 2026

@author: juani
"""
#   Paquetes de python
import numpy as np
import matplotlib.pyplot as plt


def mi_funcion_sen(vmax, dc, ff, ph, nn, fs):
    
#   Expreso en array de tiempo de muestreo por comodidad
    ts = 1/fs
    tt = np.arange(nn) * ts
    
#   Defino y devuelvo la función
    xx = dc + vmax * np.sin( 2 * np.pi * ff * tt+ ph )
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

def mi_plt_dft(x_k, fs):
    
#   Armo array de frecuencias a partir de densidad espectral 
    x_k = x_k.flatten()   
    N = len(x_k)    
    dens_espec = fs / N
    f = np.arange(N) * dens_espec
#   Separo en magnitud y fase    
    mag = np.abs(x_k)
    fase = np.angle(x_k)
#   Aplano los vectores para graficarlos
    mag = mag.flatten()
    fase = fase.flatten()

    plt.figure()

    plt.subplot(2,1,1)
    plt.stem(f, mag)
    plt.title("Magnitud")
    plt.xlabel("Frecuencia (Hz)")
    plt.ylabel("|X[k]|")

    plt.subplot(2,1,2)
    plt.stem(f, fase)
    plt.title("Fase")
    plt.xlabel("Frecuencia (Hz)")
    plt.ylabel("Fase (rad)")

    plt.tight_layout()
    plt.show()
    
#   Parámetros de la señal
ff = 1e3
vmax=1
ph=0
dc=0
 
#   Parámetros del conversor
fs=13e3
N=140

#   Llamado de la función de generación de señal
tt, xx = mi_funcion_sen( vmax = vmax*3, dc = dc, ff = ff, ph=ph, nn = N, fs = fs)
tt , xx2 = mi_funcion_sen( vmax = vmax, dc = dc, ff = ff*2, ph=ph, nn = N, fs = fs)
tt , xx3 = mi_funcion_sen( vmax = vmax/2, dc = dc, ff = ff/2, ph=ph, nn = N, fs = fs)
#   Llamado de la función de DFT
x_k = mi_dft(xx + xx2 + xx3)

#   Función de ploteo de DFT en magnitud y fase
mi_plt_dft(x_k, fs)























