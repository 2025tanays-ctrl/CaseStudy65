
import numpy as np
import pandas as pd

# Reproducibility
np.random.seed(42)

# Generate 300 software projects
n = 300

function_points = np.random.randint(50, 1001, n)
team_size = np.random.randint(2, 16, n)

# Generate effort with a gentle nonlinear relationship
effort = (
    2
    + 0.025 * function_points
    + 0.000015 * (function_points ** 2)
    - 0.15 * team_size
    + 0.015 * (function_points * team_size)
    + np.random.normal(0, 3, n)
)

# Effort cannot be negative
effort = np.maximum(effort, 1)

# Create DataFrame
df = pd.DataFrame({
    "Function_Points": function_points,
    "Team_Size": team_size,
    "Effort": np.round(effort, 2)
})

# Save CSV
df.to_csv("dataset/software_projects.csv", index=False)

print("Dataset generated successfully!")
print(df.head())
print("\nDataset shape:", df.shape)
print("\nDataset statistics:")
print(df.describe())
