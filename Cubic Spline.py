import numpy as np
import matplotlib.pyplot as plt
from scipy.interpolate import CubicSpline
T = np.array([0, 5, 10, 15, 20, 30, 40, 50, 60, 70, 80, 90, 100], dtype=float)
rho = np.array([999.9, 1000.0, 999.7, 999.1, 998.2,
                995.7, 992.2, 988.1, 983.2, 977.8,
                971.8, 965.3, 958.4])
Tgrid = np.arange(0, 101, 1)
cs_nak = CubicSpline(T, rho, bc_type='not-a-knot')
cs_nat = CubicSpline(T, rho, bc_type='natural')
slope0 = (rho[1] - rho[0]) / (T[1] - T[0])
slopeN = (rho[-1] - rho[-2]) / (T[-1] - T[-2])
cs_clamped = CubicSpline(
    T, rho,
    bc_type=((1, slope0), (1, slopeN))
)
rho_nak = cs_nak(Tgrid)
rho_nat = cs_nat(Tgrid)
rho_clamped = cs_clamped(Tgrid)
plt.figure(figsize=(10, 6))
plt.plot(Tgrid, rho_nak, label='Not-a-Knot', lw=2)
plt.plot(Tgrid, rho_nat, label='Natural', lw=2, ls='--')
plt.plot(Tgrid, rho_clamped, label='Clamped', lw=2, ls=':')
plt.plot(T, rho, 'ko', markersize=6, label='Data')
plt.xlabel('Temperature (°C)')
plt.ylabel('Density (kg/m3)')
plt.title('Water Density vs Temperature')
plt.legend()
plt.show()