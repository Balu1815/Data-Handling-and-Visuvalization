import pandas as pd
import matplotlib.pyplot as plt

file_path = r"C:\Users\Samsung\OneDrive\DHV LAB EXPERIMENTSS\SET8\Solar_Plant_Generation.csv"

df = pd.read_csv(file_path)

plt.figure(figsize=(10, 6))

for plant in df["Plant"].unique():

    data = df[df["Plant"] == plant]

    # Module temperature
    plt.plot(
        data["Date"],
        data["Module_Temp_C"],
        marker="o"
    )

    # Ambient temperature
    plt.plot(
        data["Date"],
        data["Ambient_Temp_C"],
        marker="s",
        linestyle="--"
    )

    # Direct labels at line ends
    last = data.iloc[-1]

    plt.text(
        last["Date"],
        last["Module_Temp_C"],
        plant + " Module",
        fontsize=8
    )

    plt.text(
        last["Date"],
        last["Ambient_Temp_C"],
        plant + " Ambient",
        fontsize=8
    )

plt.title("Solar Plant Temperature Analysis")
plt.xlabel("Date")
plt.ylabel("Temperature (°C)")
plt.xticks(rotation=45)
plt.grid(True)
plt.tight_layout()
plt.show()
