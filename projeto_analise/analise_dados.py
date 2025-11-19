import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# ================================
# 1) Load dataset
# ================================
df = pd.read_csv("metadata.csv")

print("\n===== PREVIEW OF DATA =====")
print(df.head())

print("\n===== INFO =====")
print(df.info())

print("\n===== STATISTICS =====")
print(df.describe())

# ================================
# 2) Detect best energy column
# ================================
energy_columns = ["site_eui", "source_eui", "eui", "energystarscore"]

energy_col = None
for col in energy_columns:
    if col in df.columns:
        energy_col = col
        break

if energy_col is None:
    raise ValueError("No valid energy column found in CSV.")

print(f"\n✔ Using energy column: {energy_col}")

# ================================
# 3) Basic Stats
# ================================
mean_val = df[energy_col].mean()
std_val = df[energy_col].std()
threshold = mean_val + 2 * std_val

print("\n===== ENERGY ANALYSIS =====")
print(f"Mean: {mean_val:.2f}")
print(f"Std Dev: {std_val:.2f}")
print(f"Outlier Threshold: {threshold:.2f}")

# ================================
# 4) Detect anomalies
# ================================
anomalies = df[df[energy_col] > threshold]
num_anomalies = len(anomalies)

print(f"\nAnomalies found: {num_anomalies}")
if num_anomalies > 0:
    print(anomalies.head())

# ================================
# 5) Automated Waste Analysis
# ================================
print("\n===== AUTOMATED WASTE DIAGNOSIS =====")

waste_score = 0

# A) High variability
if std_val > (0.30 * mean_val):
    print("- High consumption variability → possible operational inefficiency.")
    waste_score += 1

# B) Many anomalies
if num_anomalies > 0.05 * len(df):
    print("- Large number of outliers detected → energy waste likely.")
    waste_score += 1

# C) Low efficiency rating (if exists)
if "energystarscore" in df.columns:
    score_mean = df["energystarscore"].mean()
    if score_mean < 50:
        print(f"- Low EnergyStar score ({score_mean:.1f}) → inefficient building.")
        waste_score += 1

if waste_score == 0:
    print("✔ No major waste patterns detected.")
else:
    print(f"⚠ Waste Score: {waste_score} (0–3 scale) → Waste probability: HIGH")

# ================================
# 6) Automated Recommendations
# ================================
print("\n===== RECOMMENDED IMPROVEMENTS =====")

print("- Reduce peak hour operations and schedule heavy loads.")
print("- Fix insulation and improve HVAC efficiency.")
print("- Replace outdated lighting or equipment with LED/Inverter systems.")
print("- Use IoT sensors to automate power shutdown when unused.")

if waste_score >= 2:
    print("- Consider partial solar deployment to offset peak usage.")

# ================================
# 7) Economic & Environmental Gains
# ================================
print("\n===== ESTIMATED SAVINGS =====")

# Annual consumption proxy (scaled from mean EUI)
estimated_consumption_kwh = mean_val * 1000  # arbitrary but scalable baseline

# Estimated reduction
expected_reduction_percent = 0.15 + (0.05 * waste_score)  # 15% to 30%

saved_kwh = estimated_consumption_kwh * expected_reduction_percent

# Economic savings
price_kwh = 0.75  # Average Brazil price (R$/kWh)
economy_reais = saved_kwh * price_kwh

# Environmental savings
co2_factor = 0.08  # kg CO2 per kWh
saved_co2 = saved_kwh * co2_factor / 1000  # convert to tons

print(f"Expected reduction: {expected_reduction_percent*100:.1f}%")
print(f"Estimated energy saved: {saved_kwh:,.0f} kWh/year")
print(f"Estimated economic gain: R$ {economy_reais:,.2f}/year")
print(f"Estimated CO2 reduction: {saved_co2:.2f} tons/year")

# ================================
# 8) Graph
# ================================
plt.figure(figsize=(10,5))
plt.plot(df[energy_col], linewidth=1)
plt.title(f"Energy Consumption Over Time ({energy_col})")
plt.xlabel("Index")
plt.ylabel(energy_col)
plt.grid(True)
plt.tight_layout()
plt.savefig("grafico_consumo.png")
print("\n✔ Graph saved as grafico_consumo.png")
