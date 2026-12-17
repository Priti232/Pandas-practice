"""
1-how big is your dataset
2-what are the names of columns

shape and columns
"""

import pandas as pd
Data={
    "Name":["Ram","shyam","ghanshyam","aditi","jagdish","Raj","Simran"],
    "Age":[20,34,33,22,12,42,44],
    "salary":[50000,60000,70000,45000,23000,54000,65400],
    "Performance score":[45,67,32,56,89,34,55]
}

df=pd.DataFrame(Data)

print(f'shape:{df.shape}')
print(f'column names:{df.columns}')