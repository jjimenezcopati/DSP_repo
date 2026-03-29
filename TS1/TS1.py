# -*- coding: utf-8 -*-
"""
Created on Thu Mar 26 11:17:28 2026

@author: juani
"""
#   Paquetes de python
import numpy as np
import matplotlib.pyplot as plt

#   Definición de la función
def mi_funcion_sen(vmax, dc, ff, ph, nn, fs):
    ts = 1/fs
    tt = np.arange(0, step = ts , stop = N * ts)
    xx = dc + vmax * np.sin( 2 * np.pi * ff * tt+ ph )
    return tt, xx

#   Parámetros de la señal
ff = 1e3
vmax=1
ph=0
dc=0

#   Parámetros del conversor
fs=50e3
N=1000

#   Llamado de la función y ploteo
tt, xx = mi_funcion_sen( vmax = vmax, dc = dc, ff = ff, ph=ph, nn = N, fs = fs)

plt.title("Señal senoidal muestreada")

plt.xlim(0, 5/ff)
plt.ylim( -vmax*1.2 , vmax*1.2 )

plt.xlabel("Tiempo")
plt.ticklabel_format(style='sci', axis='x', scilimits=(0,0))
plt.ylabel("Amplitud [V]")

plt.text(0.05, 0.12, f"ff={ff:.2e}Hz, fs={fs:.2e}Hz", transform=plt.gca().transAxes, bbox=dict(facecolor='white', edgecolor='black'))
plt.text(0.05, 0.05, f"Muestras x ciclo: {(fs/ff):.2}", transform=plt.gca().transAxes, bbox=dict(facecolor='white', edgecolor='black'))

plt.grid()
plt.plot(tt,xx,"r.:")









