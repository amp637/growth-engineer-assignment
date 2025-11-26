import pandas as pd

FILE_PATH = "data_raw/twitter_adchannel.csv"


print("\n===== HEAD =====")
df = pd.read_csv(FILE_PATH, nrows=5)
print(df)


print("\n===== INFO =====")
df_full = pd.read_csv(FILE_PATH)
print(df_full.info())


print("\n===== SHAPE =====")
print(df_full.shape)


print("\n===== DESCRIBE =====")
print(df_full.describe())


CATEGORICAL_COLS = [c for c in df_full.columns if df_full[c].dtype == "object"]
for col in CATEGORICAL_COLS:
    unique_count = df_full[col].nunique()
    if unique_count <= 100:
        print(f"\n===== UNIQUE VALUES: {col} ({unique_count}) =====")
        print(df_full[col].unique())