import pandas as p
data=p.read_excel("./data.xlsx")
# print(data)

data["Name"]=data["Name"].str.strip().str.upper()
print(data)
# print(data.head(50))
# print(data.tail())
# print(data. info())
# print(data.shape)
# print(data.describe())
# print(data.colums)
# print(data.nunique())
# print(data.sample())