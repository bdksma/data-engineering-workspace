import sys
import pandas as pd 

print('argument', sys.argv)

month = int(sys.argv[1])

df = pd.DataFrame({"Day": [1,2], "Num_Passengers": [3,4]})
df['month'] = month
print(df.head())

df.to_parquet(f"output_{month}.parquet")

print(f'hello pipeline, month={month}')