import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
df = pd.read_csv(r'C:\Users\chunk\OneDrive\Desktop\Density of water vs temperature.csv')
Temp = df['Temp (deg-C)'].to_numpy()
Densities = df['Density (kg/m3)'].to_numpy()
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
    for index in range(len(Temp) -1):
        if T > Temp[index] and T < Temp[index + 1]:
            T_low = Temp[index]
            T_high = Temp[index + 1]
            Density_low = Densities[index]
            Density_high = Densities[index + 1]
            Density = Density_low + (Density_high - Density_low) * (T - T_low) / (T_high - T_low)
            print("Interpolated Density:", Density, "kg/m3")
temp_grid = list(range(0, 101))
density_grid = []
for t in temp_grid:
    for index in range(len(Temp) - 1):
        if t >= Temp[index] and t <= Temp[index + 1]:
            T_low = Temp[index]
            T_high = Temp[index + 1]
            Density_low = Densities[index]
            Density_high = Densities[index + 1]
            Density = Density_low + (Density_high - Density_low) * (t - T_low) / (T_high - T_low)
            density_grid.append(Density)
            break
plt.plot(temp_grid, density_grid, label='1 Degree C Grid')
plt.plot(Temp, Densities, label='Data')
plt.xlabel('Temperature (deg-C)')
plt.ylabel('Density (kg/m3)')
plt.show()

            