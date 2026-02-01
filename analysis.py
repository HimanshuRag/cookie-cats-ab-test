import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from scipy import stats

# Load dataset
df = pd.read_csv('data/cookie_cats.csv')

# Basic info
print("Dataset Info:")
print(df.info())

# Check for duplicates
print(f"\nDuplicate userids: {df['userid'].duplicated().sum()}")

# Summary statistics
print("\nSummary Statistics:")
print(df.describe())

# Group by version
print("\nCounts by version:")
print(df.groupby('version')['userid'].count())

# Distribution of game rounds (removing outlier for visualization)
plt.figure(figsize=(10, 6))
sns.boxplot(x='version', y='sum_gamerounds', data=df[df['sum_gamerounds'] < 1000])
plt.title('Distribution of Game Rounds by Version (Outliers < 1000 removed)')
plt.savefig('game_rounds_dist.png')

# Retention analysis
retention_1d = df.groupby('version')['retention_1'].mean()
retention_7d = df.groupby('version')['retention_7'].mean()

print("\n1-day Retention:")
print(retention_1d)
print("\n7-day Retention:")
print(retention_7d)

# Statistical Testing (Chi-square for retention)
def chi2_test(df, col):
    contingency_table = pd.crosstab(df['version'], df[col])
    chi2, p, dof, expected = stats.chi2_contingency(contingency_table)
    return chi2, p

chi2_1, p_1 = chi2_test(df, 'retention_1')
chi2_7, p_7 = chi2_test(df, 'retention_7')

print(f"\n1-day Retention Chi-square p-value: {p_1:.4f}")
print(f"7-day Retention Chi-square p-value: {p_7:.4f}")

# Optimized Bootstrapping
def bootstrap_retention_fast(df, col, iterations=10000):
    gate_30 = df[df['version'] == 'gate_30'][col].values
    gate_40 = df[df['version'] == 'gate_40'][col].values
    
    boot_30 = np.random.choice(gate_30, size=(iterations, len(gate_30)), replace=True).mean(axis=1)
    boot_40 = np.random.choice(gate_40, size=(iterations, len(gate_40)), replace=True).mean(axis=1)
    
    return pd.DataFrame({'gate_30': boot_30, 'gate_40': boot_40})

print("\nRunning bootstrapping...")
boot_1d = bootstrap_retention_fast(df, 'retention_1')
boot_7d = bootstrap_retention_fast(df, 'retention_7')

# Difference in retention
boot_1d['diff'] = (boot_1d['gate_30'] - boot_1d['gate_40']) / boot_1d['gate_40'] * 100
boot_7d['diff'] = (boot_7d['gate_30'] - boot_7d['gate_40']) / boot_7d['gate_40'] * 100

print(f"Probability that 1-day retention is greater for gate_30: {(boot_1d['diff'] > 0).mean():.4f}")
print(f"Probability that 7-day retention is greater for gate_30: {(boot_7d['diff'] > 0).mean():.4f}")

# Plot bootstrapping results
plt.figure(figsize=(10, 6))
sns.kdeplot(boot_7d['diff'], fill=True)
plt.axvline(0, color='red', linestyle='--')
plt.title('Bootstrap Difference in 7-day Retention (Gate 30 - Gate 40) %')
plt.xlabel('Difference %')
plt.savefig('bootstrap_7d_diff.png')
