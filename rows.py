#head() tail()
#head(n)-no of n rows from starting
#tail(n)-no of n rows from ending
#by default they return 5 elements

import pandas as pd
df=pd.read_json("sample_Data.json")

print("Display 10 rows from first")
print(df.head(10))

print("Display 10 rows from last")
print(df.tail(10))