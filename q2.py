import pandas as pd
import matplotlib.pyplot as plt
import statsmodels.api as sm
import numpy as np

file_path = r"C:\Users\Samsung\OneDrive\DHV LAB EXPERIMENTSS\SET8\Solar_Plant_Generation.csv"

df = pd.read_csv(file_path)

# Independent and dependent variables
X = df["Irradiance_W_m2"]
y = df["AC_Power_kW"]

X = sm.add_constant(X)

# Fit OLS regression model
model = sm.OLS(y, X).fit()

print(model.summary())

# Prediction values
x_new = np.linspace(
    df["Irradiance_W_m2"].min(),
    df["Irradiance_W_m2"].max(),
    100
)

X_new = sm.add_constant(x_new)

predictions = model.get_prediction(X_new).summary_frame()

# Plot results
plt.figure(figsize=(9, 5))

plt.scatter(
    df["Irradiance_W_m2"],
    y,
    label="Actual Data"
)

plt.plot(
    x_new,
    predictions["mean"],
    color="red",
    label="Regression Line"
)

# 95% confidence band
plt.fill_between(
    x_new,
    predictions["mean_ci_lower"],
    predictions["mean_ci_upper"],
    alpha=0.3,
    label="95% Confidence Band"
)

# 95% prediction band
plt.fill_between(
    x_new,
    predictions["obs_ci_lower"],
    predictions["obs_ci_upper"],
    alpha=0.2,
    label="95% Prediction Band"
)

plt.title("OLS Regression: Irradiance vs AC Power")
plt.xlabel("Irradiance (W/m²)")
plt.ylabel("AC Power (kW)")
plt.legend()
plt.grid(True)
plt.tight_layout()
plt.show()
