
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_csv("metadata.csv")

print("Prévia dos dados:")
print(df.head())

print("\nInformações gerais:")
print(df.info())

print("\nEstatísticas:")
print(df.describe())

consumo_col = None
possible = ["consumo", "energia", "kwh", "power"]
for col in df.columns:
    if col.lower() in possible:
        consumo_col = col
        break

if consumo_col is None:
    raise Exception("Nenhuma coluna de consumo encontrada.")

media = df[consumo_col].mean()
desvio = df[consumo_col].std()
limite = media + 2 * desvio

print(f"\nMédia: {media}")
print(f"Desvio: {desvio}")
print(f"Limite alto: {limite}")

anomalias = df[df[consumo_col] > limite]
print(f"Anomalias encontradas: {len(anomalias)}")

# Gráfico simples
plt.figure(figsize=(10,5))
plt.plot(df[consumo_col])
plt.title("Consumo ao longo do tempo")
plt.savefig("grafico_consumo.png")
