import os
import numpy as np
import pandas as pd

# Set random seed for reproducibility
np.random.seed(42)

n_samples = 1000
half_samples = n_samples // 2

# Label: 0 for safe, 1 for phishing
labels = np.array([0] * half_samples + [1] * half_samples)

# --- Safe URLs (label = 0) ---
# Length: 15 to 45 characters
safe_length = np.random.randint(15, 46, size=half_samples)
# Having '@' symbol: very rare (1%)
safe_at = np.random.choice([0, 1], size=half_samples, p=[0.99, 0.01])
# Count dots: 1 to 3
safe_dots = np.random.randint(1, 4, size=half_samples)
# Is HTTPS: mostly yes (85%)
safe_https = np.random.choice([0, 1], size=half_samples, p=[0.15, 0.85])

# --- Phishing URLs (label = 1) ---
# Length: 40 to 120 characters
phish_length = np.random.randint(40, 121, size=half_samples)
# Having '@' symbol: occasionally (20%)
phish_at = np.random.choice([0, 1], size=half_samples, p=[0.80, 0.20])
# Count dots: 3 to 8
phish_dots = np.random.randint(3, 9, size=half_samples)
# Is HTTPS: often non-HTTPS (70% non-HTTPS / 30% HTTPS)
phish_https = np.random.choice([0, 1], size=half_samples, p=[0.70, 0.30])

# Combine the features
url_length = np.concatenate([safe_length, phish_length])
having_at_symbol = np.concatenate([safe_at, phish_at])
count_dots = np.concatenate([safe_dots, phish_dots])
is_https = np.concatenate([safe_https, phish_https])

# Create DataFrame
df = pd.DataFrame({
    'url_length': url_length,
    'having_at_symbol': having_at_symbol,
    'count_dots': count_dots,
    'is_https': is_https,
    'label': labels
})

# Shuffle the dataset
df = df.sample(frac=1, random_state=42).reset_index(drop=True)

# Ensure dataset directory exists
os.makedirs('dataset', exist_ok=True)

# Save to CSV
output_path = 'dataset/phishing_urls.csv'
df.to_csv(output_path, index=False)
print(f"Dataset successfully created and saved to '{output_path}'")
print(df.head())
print("\nData distribution by label:")
print(df.groupby('label').mean())
