import pandas as pd
import numpy as np

np.random.seed(42)
n_samples = 100

rainfall_mm_hr = np.random.uniform(0, 100, n_samples)
traffic_speed_kmph = np.clip(80 - (rainfall_mm_hr * 0.5 + np.random.normal(0, 5, n_samples)), 10, 80)
traffic_delay_min_per_km = np.clip((100 - traffic_speed_kmph) / 2, 1, 45)

df = pd.DataFrame({
    "Rainfall_mm_hr": rainfall_mm_hr.round(2),
    "Traffic_Speed_kmph": traffic_speed_kmph.round(2),
    "Delay_min_per_km": traffic_delay_min_per_km.round(2)
})

df.to_csv("data/rainfall_traffic_data.csv", index=False)

correlation = df.corr()
mean_delay = df['Delay_min_per_km'].mean()

with open("reports/rainfall_impact_report.txt", "w") as f:
    f.write("Rainfall Impact on Urban Traffic Delay\n")
    f.write("=====================================\n\n")
    f.write(f"Mean Delay (min/km): {mean_delay:.2f}\n")
    f.write("\nCorrelation Matrix:\n")
    f.write(correlation.to_string())
    f.write("\n\nConclusion:\n")
    f.write("As rainfall increases, traffic speed tends to reduce, causing increased delays.\n")
