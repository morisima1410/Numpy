import pandas as pd 
s=pd.Series([10,20,30,40,50],index=["A","B","C","D","E"])
print("Series 1D Data:\n",s)


data={
    "Name" : ["Sima","Janvi","Ravi","Raj"],
    "Age" : [20,13,25,14],
    "Marks" : [90,80,80,60]
}
df=pd.DataFrame(data)
print("DATAFRAME(2D): \n",df)


data1={
    "A":[10,20],
    "B" :[30,40]
}
df1=pd.DataFrame(data1)
print(df1)
df3=pd.concat([df,df1],axis=0/1)
print("Two DataFrame Are Join: \n",df3)
print("COUNT OF MISS VALUE:\n",df3.isna().sum())
# print(df3.dropna())
print(df3.fillna(0))

df4=pd.merge(df,df1,how='inner',left_on='Age',right_on='A')
print("MERGE DATAFRAME:\n",df4)


df5=df1.join(df,how='inner')
print("JOIN DATAFRAME:\n",df5)


df6=pd.read_csv("data.csv")
print("READ CSV FILE:\n",df6)


df7 = pd.read_excel("Data_Excel.xlsx", engine="openpyxl")
print("READ EXCEL FILE:\n",df7)

df8 = pd.read_json("data.json")
print("READ JSON FILE:\n",df8)

print("DataFrame head:\n",df.head())
print("DataFrame tail:\n",df.tail())
print("DataFrame shape:\n",df.shape)
print("DataFrame columns:\n",df.columns)
print("DataFrame info:\n",df.info())
print("DataFrame describe:\n",df.describe())


print("Selecting a single column:\n",df["Age"])
print("Selecting multiple columns:\n",df[["Name","Marks"]])
print("Selecting rows by index:\n",df.iloc[1])
print("Selecting rows by index range:\n",df.iloc[1:3])
print("Selecting by label:\n",df.loc[1])
print("filtering rows based on condition:\n",df[df["Age"]>15])
print("filtering rows based on multiple conditions:\n",df[(df["Age"]>15) & (df["Marks"]>70)])
print("Sorting DataFrame by column:\n",df.sort_values("Marks"))
print("Sorting DataFrame by multiple columns:\n",df.sort_values(["Marks","Age"],ascending=[False,True]))
