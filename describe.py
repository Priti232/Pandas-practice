#step-1: sample data frame

import pandas as pd
Data={
    "Name":["Ram","shyam","ghanshyam","aditi","jagdish","Raj","Simran"],
    "Age":[20,34,33,22,12,42,44],
    "salary":[50000,60000,70000,45000,23000,54000,65400],
    "Performance score":[45,67,32,56,89,34,55]
}

df=pd.DataFrame(Data)
print("Sample dataframe")
print(df)
print("Desciptive  statictics")
print(df.describe())

#Standard deviation has two small and large 
# when the value are in less difference then deviation is small.
# when the value are in more difference then we say deviation is large.


