import pandas as pd
df = pd.read_csv(r"C:\Users\chunk\Downloads\DO vs T and salinity(in).csv")
temp = float(input("Enter temperature (°C): "))
sal = float(input("Enter salinity (g/L): "))
temps = list(df.iloc[:, 0])
salinities = [0, 10, 20]
for i in range(len(temps) - 1):
    if temps[i] <= temp <= temps[i + 1]:
        T1 = temps[i]
        T2 = temps[i + 1]
        break
for j in range(len(salinities) - 1):
    if salinities[j] <= sal <= salinities[j + 1]:
        S1 = salinities[j]
        S2 = salinities[j + 1]
        break
row1 = temps.index(T1)
row2 = temps.index(T2)
col1 = salinities.index(S1) + 1
col2 = salinities.index(S2) + 1
Q11 = df.iloc[row1, col1]
Q12 = df.iloc[row1, col2]
Q21 = df.iloc[row2, col1]
Q22 = df.iloc[row2, col2]
DO = (
    Q11 * (T2 - temp) * (S2 - sal)
    + Q21 * (temp - T1) * (S2 - sal)
    + Q12 * (T2 - temp) * (sal - S1)
    + Q22 * (temp - T1) * (sal - S1)
) / ((T2 - T1) * (S2 - S1))
print(f"Estimated DO = {DO:.2f} mg/L")