import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

file_path = r"C:\Users\Samsung\OneDrive\DHV LAB EXPERIMENTSS\SET8\Solar_Plant_Generation.csv"

df = pd.read_csv(file_path)

# Calculate inverter efficiency
df["Efficiency"] = (df["AC_Power_kW"] / df["DC_Power_kW"]) * 100

print("Inverter Efficiency:")
print(df[["Date", "Plant", "Efficiency"]])

# Grouped bar chart
plt.figure(figsize=(9, 5))

sns.barplot(
    data=df,
    x="Date",
    y="Efficiency",
    hue="Plant"
)

plt.title("Solar Plant Inverter Efficiency")
plt.xlabel("Date")
plt.ylabel("Efficiency (%)")
plt.legend(title="Plant")
plt.tight_layout()
plt.show()
