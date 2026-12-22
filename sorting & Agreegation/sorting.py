#sorting data
# A B C D

#sorting data in 1 column sort_values()
#df.sort_values(by="Column Name",True/False, inplace=True)

import pandas as pd

data={
    "name":['Arun','Varun','karan'],
    "Age":[10,20,30],
    "Salary":[10000,20000,30000]
}
df=pd.DataFrame(data)
df.sort_values(by="Age",ascending=False,inplace=True)
print("Sorted age by descending")
print(df)