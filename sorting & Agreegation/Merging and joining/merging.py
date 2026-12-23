#pd.merge(df1,df2,on="Column_name",how="type of join")

import pandas as pd

#customers dataframe
df_customers=pd.DataFrame({
    'customerID':[1,2,3],
    'Name':['Ramesh','suresh','kalpesh']
})

#order dataframe
df_order=pd.DataFrame({
    'customerID':[1,2,4],
    'orderAmount':[250,450,350]
})

#merge
#inner join
df_merge=pd.merge(df_customers,df_order,on="customerID",how="inner")
print('inner join')
print(df_merge)

#Outer join
df_merge=pd.merge(df_customers,df_order,on="customerID",how="outer")
print('outer join')
print(df_merge)

#left join
df_merge=pd.merge(df_customers,df_order,on="customerID",how="left")
print('left join')
print(df_merge)

#right join
df_merge=pd.merge(df_customers,df_order,on="customerID",how="right")
print('right join')
print(df_merge)







