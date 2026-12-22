import pandas as pd
# s=pd.Series([10,20,30,40,50,60])
# # print("Series DataSet:\n",s)
# s1=pd.Series([10,20,30,40,50],index=["A","B","C","D","E"])
# print(s1)


data={
    "Name":["Sima","Janvi"],
    "Age":[19,13],
    "City":["Surendnagar","Surendnagar"],
    "Course":["AIML","python"],
    "Moblie_Number":["1212121212","1313131313"]
}

data1={
    "index-1":[10,20,30,40],
    "index-2":[50,60,70,80]
}
df1=pd.DataFrame(data1)
print(df1)
df=pd.DataFrame(data)

# df1=pd.read_csv("data.csv")
# print(df1.head())
# print(df1.shape)
# # # print(df)
print(pd.concat([df,df1],axis=0/1))
df2=df1.join(df)
print(df2)
# print(df2.isna().sum())
# # print(df2.dropna())
# print(df2.fillna(10))


# df=pd.read_csv("data.csv")
# print(df.head())


# df = pd.read_excel("Book1.xlsx", engine="openpyxl")

# print("Excel Data:")
# print(df)


df = pd.read_json("data.json")

# print(df.head())
# print("Age")

# print(df["age"])
# print("Multiple Columns")
# print(df[["name","marks"]])
# print("index")
# print(df.iloc[1])
# print("label")
# print(df.loc[0,"name"])
# print("AGE ")
# print(df[df["age"]>20])
# print("Short Marks")
# print(df.sort_values("marks"))
# print("ascending ")
# print(df.sort_values("marks",ascending=False))
# print("add/remove")
# df["Result"]=["pass","fail","pass","fail","fail"]
# print(df)
# print("drop")
# print(df.drop("age",axis=1))
print("drop:",df2.isnull())
print("sum:",df2.isnull().sum())
# print(df2.dropna())
print(df2.fillna(0))
print("Mean")
print(df["marks"].mean())
print("Sum")
print(df["marks"].sum())
print("Max")
print(df["marks"].max())
print("Min")
print(df["marks"].min())
print("Count")
print(df["marks"].count())
