import pandas as pd
import numpy as np

df=pd.read_csv("D:\Samarth\Code\Python\indian_employee_data.csv")


print(df.head())
print(df.isnull().sum())

df.fillna({
    "Salary_INR":df["Salary_INR"].mean(),
    "Performance_Rating":df["Performance_Rating"].median()
    
},inplace=True)


df.replace([np.inf,-np.inf],np.nan,inplace=True)
df.fillna(df.select_dtypes(include="number").mean(), inplace=True)
df.drop_duplicates(inplace=True) 

df["Salary_INR"]=np.where(df["Salary_INR"]<0,df["Salary_INR"].mean(),df["Salary_INR"])
salary_mean=df["Salary_INR"].mean()
salary_std=df["Salary_INR"].std()

lower=salary_mean-(3*salary_std)
higher=salary_mean+(3*salary_std)

df = df[(df["Salary_INR"] >= lower) & (df["Salary_INR"] <= higher)]

df.to_csv("Cleaned_Indian_employee_data.csv",index=False)

print("Project complete")