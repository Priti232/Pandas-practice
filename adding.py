
import pandas as pd
Data={
    "Name":["Ram","shyam","ghanshyam","aditi","jagdish","Raj","Simran"],
    "Age":[20,34,33,22,12,42,44],
    "salary":[50000,60000,70000,45000,23000,54000,65400],
    "Performance score":[45,67,32,56,89,34,55]
}

df=pd.DataFrame(Data)


#Square brackets df["Column_name"]=some_data

df["Bonus"]=df["salary"]*0.1
print(df)
 
 #using insert()
 #df.insert(loc,"Column_Name",some_data)
 
df.insert(0,"Employee id",[10,20,30,40,50,60,70])
print(df)
 