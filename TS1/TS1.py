# -*- coding: utf-8 -*-
"""
Created on Thu Mar 26 11:17:28 2026

@author: juani
"""
#   Paquetes de python
import numpy as np
import matplotlib.pyplot as plt
import scipy.signal as sp

#   Definición de la función
def mi_funcion_sen(vmax, dc, ff, ph, nn, fs):
    ts = 1/fs
    tt = np.arange(nn) * ts
    xx = dc + vmax * np.sin( 2 * np.pi * ff * tt + ph )
    return tt, xx

#   Definición de función cuadrada
def mi_funcion_square(vmax, dc, ff, duty, nn, fs):
    ts = 1/fs
    tt = np.arange(nn) * ts
    xx = dc + vmax * sp.square(2 * np.pi * ff * tt, duty=duty)
    return tt, xx

#   Definición de función triangular
def mi_funcion_sawtooth(vmax, dc, ff, ramp, nn, fs):
    ts = 1/fs
    tt = np.arange(nn) * ts
    xx = dc + vmax * sp.sawtooth(2 * np.pi * ff * tt, width=ramp)
    return tt, xx    


#   Parámetros de la señal
ff = 10
vmax=3
ph=0
dc=3
 
#   Parámetros del conversor
fs=1000
N=1000

#   Llamado de la función y ploteo
tt,xx = mi_funcion_sawtooth(vmax, dc, ff, 0.9, N, fs)
plt.title("Señal senoidal muestreada")

plt.xlim(0, 5/ff)
plt.ylim( dc-vmax*1.2 , dc+vmax*1.2 )

plt.xlabel("Tiempo")

plt.ylabel("Amplitud [V]")

plt.text(0.05, 0.12, f"ff={ff}Hz, fs={fs}Hz", transform=plt.gca().transAxes, bbox=dict(facecolor='white', edgecolor='black'))
plt.text(0.05, 0.05, f"Muestras x ciclo: {(fs/ff):.2}", transform=plt.gca().transAxes, bbox=dict(facecolor='white', edgecolor='black'))

plt.grid()
plt.plot(tt,xx,"r.:")









