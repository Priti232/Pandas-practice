
import pandas as pd

data={
    "name":['Arun','Varun','karan','Narun','marun'],
    "Age":[10,20,30,56,22],
    "Salary":[10000,20000,30000,43000,23000]
}
df=pd.DataFrame(data)
grouped=df.groupby["Age"]["Salary"].sum()
print(grouped)

""" df.groupby("Age")
 like   age=22>[45000]
    age=28[50000,48000]
    age=34[60000,52000]
    
"""