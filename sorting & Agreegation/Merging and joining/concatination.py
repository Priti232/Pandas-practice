"""
    vertically (row-wise)
    horizontally(column wise)
    
    pd.concate([df1,df2],axis=0,ignore_index=True)
    
    [df1,df2]=
    axis=0 //row  default value
    axis=1// column
    
    ignore_index=True
"""
#vertically
import pandas as pd

#region 1
df_region1=pd.DataFrame({
    'customerId':[1,2],
    'Name':['Gopal','Raju']
})

#region 2
df_region2=pd.DataFrame({
    'customerId':[1,2],
    'Name':['shyamm','babuuu']
})

#concatinate vertically
df_concat=pd.concat([df_region1,df_region2],axis=1,ignore_index=True)
print(df_concat)