"""df["column name"].mean()
df["column name"].sum()
df["column name"].min()
df["column name"].max()"""
 
import pandas as pd
 
data={"Name":['Arun','Varun','Karan'],
       "Age":[28,40,5],
       "salary":[10000,20000,30000]
       }
 
df=pd.DataFrame(data)
 
avg_salary=df['salary'].mean()
print(avg_salary)