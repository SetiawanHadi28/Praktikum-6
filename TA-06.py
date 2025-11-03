import numpy as np
import matplotlib.pyplot as plt
from scipy.integrate import odeint

# Parameter
C = 4e5
k = 40
T_env = 34
T0 = 34
t = np.linspace(0, 36000, 1000)

def model(T, t, Q_in, Q_AC):
    dTdt = -(k/C)*(T - T_env) + (Q_in - Q_AC)/C
    return dTdt

# 1. STEP INPUT
Q_in = 800
Q_AC = 1200
T_step = odeint(model, T0, t, args=(Q_in, Q_AC))

# 2. RAMP INPUT (AC naik bertahap)
Q_in = 800
Q_AC_ramp = 800 + 40*(t/3600)  # naik 40 W tiap jam
T_ramp = []
T_current = T0
for i in range(len(t)):
    dTdt = -(k/C)*(T_current - T_env) + (Q_in - Q_AC_ramp[i])/C
    T_current += dTdt * (t[1]-t[0])
    T_ramp.append(T_current)
T_ramp = np.array(T_ramp)

# 3. SINUSOIDAL INPUT (panas lingkungan berubah)
Q_in_sin = 800 + 200*np.sin(2*np.pi*t/(6*3600))
T_sin = odeint(model, T0, t, args=(Q_in_sin.mean(), 1200))

# 4. IMPULSE INPUT (lonjakan panas singkat)
Q_in_imp = np.where((t>=1000)&(t<=1100), 5000, 800)
T_imp = []
T_current = T0
for i in range(len(t)):
    dTdt = -(k/C)*(T_current - T_env) + (Q_in_imp[i] - 1200)/C
    T_current += dTdt * (t[1]-t[0])
    T_imp.append(T_current)
T_imp = np.array(T_imp)

# --- PLOT SEMUA GRAFIK ---
plt.figure(figsize=(10,8))
plt.subplot(2,2,1)
plt.plot(t/3600, T_step, 'b')
plt.title('Step Input')
plt.ylabel('Suhu (°C)')

plt.subplot(2,2,2)
plt.plot(t/3600, T_ramp, 'g')
plt.title('Ramp Input')

plt.subplot(2,2,3)
plt.plot(t/3600, T_sin, 'orange')
plt.title('Sinusoidal Input')
plt.xlabel('Waktu (jam)')
plt.ylabel('Suhu (°C)')

plt.subplot(2,2,4)
plt.plot(t/3600, T_imp, 'r')
plt.title('Impulse Input')
plt.xlabel('Waktu (jam)')

plt.suptitle('Simulasi Respon Suhu Ruangan terhadap Berbagai Input')
plt.tight_layout()
plt.show()
