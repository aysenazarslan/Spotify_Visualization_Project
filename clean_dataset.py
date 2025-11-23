import pandas as pd
import numpy as np

# ============================================================
# 1. Load raw dataset
# ============================================================
df_original = pd.read_csv("dataset.csv")

# ============================================================
# 2. Remove unnecessary column (e.g., 'Unnamed: 0' from exports)
# ============================================================
df = df_original.copy()
if "Unnamed: 0" in df.columns:
    df = df.drop(columns=["Unnamed: 0"])

# ============================================================
# 3. Trim whitespace in string columns
# ============================================================
object_cols = df.select_dtypes(include=["object"]).columns
df[object_cols] = df[object_cols].apply(lambda col: col.str.strip())

# ============================================================
# 4. Fill missing values
#      - numeric columns → median
#      - categorical/boolean → mode
# ============================================================
num_cols = df.select_dtypes(include=["float64", "int64"]).columns
df[num_cols] = df[num_cols].fillna(df[num_cols].median())

cat_cols = df.select_dtypes(include=["object", "bool"]).columns
for col in cat_cols:
    df[col] = df[col].fillna(df[col].mode()[0])

# ============================================================
# 5. Basic outlier filtering
#      - remove songs too short (<30s) or too long (>20 min)
#      - remove rows with invalid tempo (tempo = 0)
# ============================================================
df = df[(df['duration_ms'] > 30000) & (df['duration_ms'] < 1200000)]
df = df[df['tempo'] > 0]

# ============================================================
# 6. Save cleaned dataset
# ============================================================
df.to_csv("clean_dataset.csv", index=False)
print("Cleaned data saved as 'clean_dataset.csv'. Shape:", df.shape)