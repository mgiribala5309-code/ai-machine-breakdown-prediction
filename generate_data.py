"""Generate 1,500 SYNTHETIC machine records (demo only, not real factory data)."""
import numpy as np, pandas as pd
rng = np.random.default_rng(42)
n = 1500
df = pd.DataFrame({
    "operating_hours": rng.integers(100, 5000, n),
    "temperature": rng.normal(65, 12, n).round(1),
    "vibration": rng.normal(4, 1.5, n).clip(0.5, 10).round(2),
    "pressure": rng.normal(6, 1.2, n).clip(1, 10).round(2),
    "previous_breakdowns": rng.integers(0, 6, n),
    "days_since_maintenance": rng.integers(1, 200, n),
})
score = (0.0004*df.operating_hours + 0.04*(df.temperature-65) + 0.35*(df.vibration-4)
         + 0.15*(df.pressure-6) + 0.3*df.previous_breakdowns
         + 0.012*df.days_since_maintenance - 2.6 + rng.normal(0, 0.6, n))
df["breakdown"] = (1/(1+np.exp(-score)) > 0.5).astype(int)
df.to_csv("dataset/machine_data.csv", index=False)
print("Saved dataset/machine_data.csv", df.shape, "breakdown rate:", df.breakdown.mean().round(2))
