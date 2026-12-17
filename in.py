import pandas as pd


data={
    "Name":["ram","Shyam","Ghanshyam"],
    "Age":[10,20,30],
    "City":['Nagpur','Mumbai','delhi']
}

df=pd.DataFrame(data)

print("Displaying the info of data set")
print(df.info())
