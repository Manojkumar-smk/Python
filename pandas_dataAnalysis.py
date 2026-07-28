import pandas as pd
print(pd.__version__)

df = pd.read_csv(filepath_or_buffer='insurance_data.csv')

print(df.head())
