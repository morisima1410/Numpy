import pandas as pd 
s=pd.Series([10,20,30,40,50],index=["A","B","C","D","E"])
print("Series 1D Data:\n",s)


data={
    "Name" : ["Sima","Janvi","Ravi","Raj"],
    "Age" : [20,13,25,14],
    "Marks" : [90,80,70,60]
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
