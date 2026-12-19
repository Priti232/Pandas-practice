#fillna()
#fillna(value,inplace=True)


import pandas as pd
Data={
    "Name":["Ram","shyam","ghanshyam","aditi","jagdish","Raj","Simran"],
    "Age":[20,34,33,22,12,42,44],
    "salary":[50000,60000,70000,45000,23000,54000,65400],
    "Performance score":[45,67,32,56,89,34,55]
}

df=pd.DataFrame(Data)
print(df)


#df.fillna(0,inplace=True)

df['Age'].fillna(df['Age'].mean(),inplace=True)
df['salary'].fillna(df['salary'].mean(),inplace=True)
print(df)

