import pandas as pd
Data={
    "Name":["Ram","shyam","ghanshyam","aditi","jagdish","Raj","Simran"],
    "Age":[20,34,33,22,12,42,44],
    "salary":[50000,60000,70000,45000,23000,54000,65400],
    "Performance score":[45,67,32,56,89,34,55]
}

df=pd.DataFrame(Data)

#one condition salary is greater than 50000
highsalary=df[df['salary']>50000]
print("Employee with salary>50000")
print(highsalary)

#two condition salary is greater than 50000 and age is greater than 30
#using & when both condition is true
condition=df[(df['salary']>50000) & (df["Age"]>30)]
print("Employee with salary>50000 & age greater than 30")
print(condition)

#using OR when if only one condition is true then its okay
filteredOR=df[(df["Age"]>35) |(df["Performance score"]>90)]
print("Employee older than 35 OR performance score>90")
print(filteredOR)

