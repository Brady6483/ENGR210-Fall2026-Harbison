import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
df = pd.read_csv(r'C:\Users\chunk\OneDrive\Desktop\Density of water vs temperature.csv')
Temp = df['Temp (deg-C)'].to_numpy()
Densities = df['Density (kg/m3)'].to_numpy()
n = len(Temp)
m = n - 1
a = Densities[:-1]
b = np.zeros(m)
c = np.zeros(m)
c[0] = 0
b[0] = (Densities[1] - Densities[0]) / (Temp[1] - Temp[0])
for i in range(m - 1):
    h = Temp[i + 1] - Temp[i]
    c[i] = (Densities[i + 1] - a[i] - b[i] * h) / h**2
    b[i + 1] = b[i] + 2 * c[i] * h
h = Temp[-1] - Temp[-2]
c[-1] = (Densities[-1] - a[-1] - b[-1] * h) / h**2
def quadratic_spline(x):
    for i in range(len(Temp) - 1):
        if x >= Temp[i] and x <= Temp[i + 1]:
            dx = x - Temp[i]
            return a[i] + b[i] * dx + c[i] * dx**2
    return None
T = float(input("Input target temp: "))
if T < 0 or T > 100:
    print("Temp is out of range")
else:
    found_exact = False
    for index in range(len(Temp)):
        if T == Temp[index]:
            exact_density = Densities[index]
            print("Exact Density Value:", exact_density, "kg/m3")
            found_exact = True
            break
    if found_exact == False:
        Density = quadratic_spline(T)
        print("Quadratic Spline Density:", Density, "kg/m3")
temp_grid = list(range(0, 101))
density_grid = []
for t in temp_grid:
    Density = quadratic_spline(t)
    if Density is not None:
        density_grid.append(Density)
plt.plot(temp_grid[:len(density_grid)],
         density_grid,
         label='Quadratic Spline')
plt.plot(Temp,
         Densities,
         label='Data')
plt.xlabel('Temperature (deg-C)')
plt.ylabel('Density (kg/m3)')
plt.title('Water Density vs Temperature')
plt.legend()
plt.show()